# String encoder
from .tables.legacy import get_legacy_offset


def _get_offset():
    """Get the encoding offset value."""
    return get_legacy_offset()


def encode_char(c: str) -> int:
    """
    Encode a single character to its numeric value.
    
    Args:
        c: A single lowercase letter a-z
        
    Returns:
        Encoded value (0-25)
    """
    if not c or len(c) != 1:
        return 0
    
    c = c.lower()
    if not c.isalpha():
        return 0
    
    offset = _get_offset()
    base = ord(c) - ord('a')
    return (base + offset) % 26


def encode(s: str) -> int:
    """
    Encode a string to its numeric value.
    
    The encoding sums the encoded values of all alphabetic characters.
    
    Args:
        s: Input string (only lowercase letters are processed)
        
    Returns:
        Total encoded value
        
    Examples:
        encode("abc") -> sum of encoded values of 'a', 'b', 'c'
    """
    if not s:
        return 0
    
    total = 0
    for c in s:
        if c.isalpha():
            total += encode_char(c)
    
    return total



