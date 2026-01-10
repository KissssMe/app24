# Validation utilities
from typing import Any, Optional


class ValidationError(Exception):
    """Raised when validation fails."""
    pass


def validate_positive(value: float, name: str = 'value') -> float:
    """Validate that value is positive."""
    if value <= 0:
        raise ValidationError(f"{name} must be positive, got {value}")
    return value


def validate_range(value: float, min_val: float, max_val: float, 
                   name: str = 'value') -> float:
    """Validate that value is within range."""
    if not (min_val <= value <= max_val):
        raise ValidationError(
            f"{name} must be in [{min_val}, {max_val}], got {value}"
        )
    return value


def validate_not_none(value: Any, name: str = 'value') -> Any:
    """Validate that value is not None."""
    if value is None:
        raise ValidationError(f"{name} cannot be None")
    return value


def validate_type(value: Any, expected_type: type, name: str = 'value') -> Any:
    """Validate that value is of expected type."""
    if not isinstance(value, expected_type):
        raise ValidationError(
            f"{name} must be {expected_type.__name__}, got {type(value).__name__}"
        )
    return value


# Unused validators
def _validate_list_length(lst: list, min_len: int, max_len: Optional[int] = None) -> list:
    if len(lst) < min_len:
        raise ValidationError(f"List too short: {len(lst)} < {min_len}")
    if max_len and len(lst) > max_len:
        raise ValidationError(f"List too long: {len(lst)} > {max_len}")
    return lst


def _validate_numeric(value: Any) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        raise ValidationError(f"Cannot convert {value} to numeric")

