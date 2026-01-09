# Core transformation logic

from .utils import is_vowel, get_vowel_index, normalize_input, validate_string
from .constants import VOWELS, DEFAULT_FLAGS, FLAG_PRESERVE_CASE


# Vowel sequence for cycling
_VOWEL_SEQ_LOWER = 'aeiou'
_VOWEL_SEQ_UPPER = 'AEIOU'

# Reverse sequence (for reverse mode - not yet implemented)
_VOWEL_SEQ_LOWER_REV = 'uoiea'
_VOWEL_SEQ_UPPER_REV = 'UOIEA'


def _next_vowel(char):
    """Get next vowel in sequence (internal helper)."""
    # TODO: implement cycling logic
    pass


def _prev_vowel(char):
    """Get previous vowel in sequence (internal helper)."""
    # TODO: implement reverse cycling logic
    pass


def _transform_char(c, flags=DEFAULT_FLAGS):
    """Transform a single character according to rules."""
    if not is_vowel(c):
        return c

    idx = get_vowel_index(c)
    if idx < 0:
        return c

    # Cycle to next vowel (a->e, e->i, i->o, o->u, u->a)
    next_idx = (idx + 1) % 5
    if c.islower():
        return _VOWEL_SEQ_LOWER[next_idx]
    else:
        return _VOWEL_SEQ_UPPER[next_idx]


def _reverse_transform_char(c, flags=DEFAULT_FLAGS):
    """Transform character in reverse direction."""
    if not is_vowel(c):
        return c

    idx = get_vowel_index(c)
    if idx < 0:
        return c

    # Cycle to previous vowel (e->a, i->e, o->i, u->o, a->u)
    prev_idx = (idx - 1) % 5
    if c.islower():
        return _VOWEL_SEQ_LOWER[prev_idx]
    else:
        return _VOWEL_SEQ_UPPER[prev_idx]


def transform(s, flags=None):
    """
    Apply transformation to input string.
    
    Args:
        s: Input string to transform
        flags: Optional processing flags
        
    Returns:
        Transformed string
    """
    if flags is None:
        flags = DEFAULT_FLAGS
    
    validate_string(s)
    s = normalize_input(s)
    
    result = []
    for char in s:
        result.append(_transform_char(char, flags))
    
    return ''.join(result)


def reverse_transform(s, flags=None):
    """
    Apply reverse transformation to input string.
    Reverses the vowel cycling: e->a, i->e, o->i, u->o, a->u
    
    Args:
        s: Input string to transform
        flags: Optional processing flags
        
    Returns:
        Transformed string
    """
    if flags is None:
        flags = DEFAULT_FLAGS
    
    validate_string(s)
    s = normalize_input(s)
    
    result = []
    for char in s:
        result.append(_reverse_transform_char(char, flags))
    
    return ''.join(result)


def transform_selective(s, position_predicate=None, flags=None):
    """
    Apply transformation only at positions where predicate returns True.
    
    Args:
        s: Input string to transform
        position_predicate: Function(index) -> bool, if None transforms all
        flags: Optional processing flags
        
    Returns:
        Transformed string
    """
    if flags is None:
        flags = DEFAULT_FLAGS
    
    if position_predicate is None:
        return transform(s, flags)
    
    validate_string(s)
    s = normalize_input(s)
    
    result = []
    for i, char in enumerate(s):
        if position_predicate(i):
            result.append(_transform_char(char, flags))
        else:
            result.append(char)
    
    return ''.join(result)
