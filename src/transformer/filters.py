# Input/output filters for transformer

import re
from typing import Optional
from .constants import VOWELS, CONSONANTS


class InputFilter:
    """Pre-processing filters for input strings."""
    
    @staticmethod
    def strip_whitespace(s: str) -> str:
        """Remove leading/trailing whitespace."""
        return s.strip()
    
    @staticmethod
    def collapse_spaces(s: str) -> str:
        """Collapse multiple spaces into one."""
        return re.sub(r' +', ' ', s)
    
    @staticmethod
    def remove_digits(s: str) -> str:
        """Remove all digit characters."""
        return re.sub(r'\d', '', s)
    
    @staticmethod
    def normalize_unicode(s: str) -> str:
        """Normalize unicode to NFC form."""
        import unicodedata
        return unicodedata.normalize('NFC', s)


class OutputFilter:
    """Post-processing filters for output strings."""
    
    @staticmethod  
    def capitalize_first(s: str) -> str:
        """Capitalize first character."""
        return s.capitalize() if s else s
    
    @staticmethod
    def uppercase_vowels(s: str) -> str:
        """Convert all vowels to uppercase."""
        result = []
        for c in s:
            if c.lower() in 'aeiou':
                result.append(c.upper())
            else:
                result.append(c)
        return ''.join(result)
    
    @staticmethod
    def mask_consonants(s: str, mask_char: str = '*') -> str:
        """Replace consonants with mask character."""
        result = []
        for c in s:
            if c.lower() in 'bcdfghjklmnpqrstvwxyz':
                result.append(mask_char)
            else:
                result.append(c)
        return ''.join(result)


class FilterChain:
    """Chain multiple filters together."""
    
    def __init__(self):
        self._filters = []
    
    def add(self, filter_func):
        """Add a filter to the chain."""
        self._filters.append(filter_func)
        return self
    
    def apply(self, s: str) -> str:
        """Apply all filters in sequence."""
        result = s
        for f in self._filters:
            result = f(result)
        return result
    
    def clear(self):
        """Remove all filters."""
        self._filters.clear()


# Pre-built filter chains
DEFAULT_INPUT_CHAIN = FilterChain().add(InputFilter.strip_whitespace)
DEFAULT_OUTPUT_CHAIN = FilterChain()

# Special chain for "enhanced" mode (not actually used)
ENHANCED_INPUT_CHAIN = (
    FilterChain()
    .add(InputFilter.strip_whitespace)
    .add(InputFilter.collapse_spaces)
    .add(InputFilter.normalize_unicode)
)

