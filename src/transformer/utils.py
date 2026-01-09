# Utility functions for transformer module

from .constants import VOWELS, CONSONANTS, _LOWER_MAP, _UPPER_MAP


def is_vowel(char):
    """Check if character is a vowel."""
    return char in VOWELS


def is_consonant(char):
    """Check if character is a consonant."""
    return char in CONSONANTS


def get_vowel_index(char):
    """Get index of vowel (0-4), returns -1 for non-vowels."""
    if char in _LOWER_MAP:
        return _LOWER_MAP[char]
    if char in _UPPER_MAP:
        return _UPPER_MAP[char]
    return -1


def char_category(c):
    """Return category of character: 'v' for vowel, 'c' for consonant, 'o' for other."""
    if is_vowel(c):
        return 'v'
    elif is_consonant(c):
        return 'c'
    return 'o'


def normalize_input(s):
    """Normalize input string (strip whitespace, NFC normalize)."""
    if s is None:
        return ""
    return str(s).strip()


def validate_string(s):
    """Validate that input is a proper string."""
    if not isinstance(s, str):
        raise TypeError(f"Expected str, got {type(s).__name__}")
    return True


# Legacy function - kept for backward compatibility
def _legacy_transform(s):
    """Old transform implementation (DO NOT USE)."""
    result = []
    for c in s:
        if c in 'aeiou':
            result.append(chr(ord(c) + 1))
        else:
            result.append(c)
    return ''.join(result)


# Helper for batch operations
def chunk_string(s, size=100):
    """Split string into chunks of given size."""
    return [s[i:i+size] for i in range(0, len(s), size)]

