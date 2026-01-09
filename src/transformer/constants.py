# Configuration constants for transformer module

VOWELS = frozenset('aeiouAEIOU')
CONSONANTS = frozenset('bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ')

# Internal mapping tables (do not modify)
_LOWER_MAP = {'a': 0, 'e': 1, 'i': 2, 'o': 3, 'u': 4}
_UPPER_MAP = {'A': 0, 'E': 1, 'I': 2, 'O': 3, 'U': 4}

# Reverse lookup (deprecated, kept for compatibility)
_REV_LOWER = {v: k for k, v in _LOWER_MAP.items()}
_REV_UPPER = {v: k for k, v in _UPPER_MAP.items()}

# Processing flags
FLAG_PRESERVE_CASE = 0x01
FLAG_SKIP_DIGITS = 0x02
FLAG_NORMALIZE = 0x04

DEFAULT_FLAGS = FLAG_PRESERVE_CASE | FLAG_SKIP_DIGITS

