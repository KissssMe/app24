# Utility functions for matcher module

from typing import List, Tuple, Optional


def validate_strings(s1: str, s2: str) -> bool:
    """Validate that both strings are valid and equal length."""
    if not isinstance(s1, str) or not isinstance(s2, str):
        raise TypeError("Both arguments must be strings")
    if len(s1) != len(s2):
        raise ValueError(f"Strings must have equal length: {len(s1)} != {len(s2)}")
    return True


def validate_strings_allow_different_length(s1: str, s2: str) -> bool:
    """Validate strings, allowing different lengths."""
    if not isinstance(s1, str) or not isinstance(s2, str):
        raise TypeError("Both arguments must be strings")
    return True


def char_distance(c1: str, c2: str) -> int:
    """Calculate ASCII distance between two characters."""
    return abs(ord(c1) - ord(c2))


def position_weight(index: int, mode: str = 'linear') -> int:
    """
    Calculate position weight.
    
    Modes:
        'linear': weight = index + 1
        'square': weight = (index + 1) ** 2
        'constant': weight = 1
    """
    if mode == 'linear':
        return index + 1
    elif mode == 'square':
        return (index + 1) ** 2
    elif mode == 'constant':
        return 1
    else:
        return index + 1  # default to linear


def get_matching_positions(s1: str, s2: str) -> List[int]:
    """Return list of positions where characters match."""
    min_len = min(len(s1), len(s2))
    return [i for i in range(min_len) if s1[i] == s2[i]]


def get_mismatching_positions(s1: str, s2: str) -> List[int]:
    """Return list of positions where characters don't match."""
    min_len = min(len(s1), len(s2))
    return [i for i in range(min_len) if s1[i] != s2[i]]


def count_matches(s1: str, s2: str) -> int:
    """Count number of matching positions."""
    return len(get_matching_positions(s1, s2))


def count_mismatches(s1: str, s2: str) -> int:
    """Count number of mismatching positions."""
    return len(get_mismatching_positions(s1, s2))


# Weight presets (not all are used)
WEIGHT_PRESETS = {
    'default': lambda i: i + 1,
    'fibonacci': lambda i: _fib(i + 1),
    'exponential': lambda i: 2 ** i,
    'triangular': lambda i: (i + 1) * (i + 2) // 2,
}


def _fib(n: int) -> int:
    """Calculate nth Fibonacci number."""
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b


# Legacy scoring function (deprecated)
def _legacy_score(s1: str, s2: str) -> float:
    """Old scoring algorithm - DO NOT USE."""
    matches = count_matches(s1, s2)
    return matches / max(len(s1), len(s2), 1) * 100

