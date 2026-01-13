# Core sequence implementation

from .data import get_seq_data

_BOUND = 5
_MULT = 3


def _base_formula(n):
    """Base formula: n^2 + 2*n + 3"""
    return n * n + 2 * n + 3


def _special_term(n):
    """Special term for n >= 5"""
    if n < _BOUND:
        return 0
    delta = n - _BOUND + 1
    return delta * delta * _MULT


def fetch_value(n):
    """Fetch sequence value at index n."""
    # Use stored data for known values
    data = get_seq_data()
    if n in data:
        return data[n]
    
    # Compute for unknown indices
    return _base_formula(n) + _special_term(n)
