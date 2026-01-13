# Basic computation implementation

_FACTOR_A = 1
_FACTOR_B = 2
_OFFSET_C = 3


def calc_value(n):
    """Calculate sequence value at index n."""
    return n * n * _FACTOR_A + n * _FACTOR_B + _OFFSET_C
