# Input validation for transformer module

from typing import Any, Optional, Union
import re


class ValidationError(Exception):
    """Raised when validation fails."""
    pass


class InputValidator:
    """Validates input before transformation."""
    
    MAX_LENGTH = 10000
    MIN_LENGTH = 0
    
    @classmethod
    def validate(cls, value: Any, strict: bool = True) -> str:
        """
        Validate input value.
        
        Args:
            value: Input to validate
            strict: If True, raise on invalid; if False, try to coerce
            
        Returns:
            Validated string
            
        Raises:
            ValidationError: If validation fails in strict mode
        """
        # None check
        if value is None:
            if strict:
                raise ValidationError("Input cannot be None")
            return ""
        
        # Type check
        if not isinstance(value, str):
            if strict:
                raise ValidationError(f"Expected str, got {type(value).__name__}")
            value = str(value)
        
        # Length check
        if len(value) > cls.MAX_LENGTH:
            if strict:
                raise ValidationError(f"Input too long: {len(value)} > {cls.MAX_LENGTH}")
            value = value[:cls.MAX_LENGTH]
        
        return value
    
    @classmethod
    def is_valid(cls, value: Any) -> bool:
        """Check if value is valid without raising."""
        try:
            cls.validate(value, strict=True)
            return True
        except ValidationError:
            return False


class PatternValidator:
    """Validates input against patterns."""
    
    # Common patterns
    ALPHA_ONLY = re.compile(r'^[a-zA-Z]*$')
    ALPHANUMERIC = re.compile(r'^[a-zA-Z0-9]*$')
    NO_SPECIAL = re.compile(r'^[a-zA-Z0-9\s]*$')
    
    @classmethod
    def matches(cls, value: str, pattern: re.Pattern) -> bool:
        """Check if value matches pattern."""
        return bool(pattern.match(value))
    
    @classmethod
    def validate_alpha(cls, value: str) -> bool:
        """Check if value contains only alphabetic characters."""
        return cls.matches(value, cls.ALPHA_ONLY)


# Validation result container
class ValidationResult:
    """Container for validation results."""
    
    def __init__(self, valid: bool, value: Optional[str] = None, 
                 errors: Optional[list[str]] = None):
        self.valid = valid
        self.value = value
        self.errors = errors or []
    
    def __bool__(self):
        return self.valid
    
    @classmethod
    def success(cls, value: str) -> 'ValidationResult':
        return cls(True, value)
    
    @classmethod  
    def failure(cls, *errors: str) -> 'ValidationResult':
        return cls(False, None, list(errors))

