# Public API
from .core import _process


def compute(n, mode=0):
    """Compute transformation of n with given mode."""
    if not isinstance(n, int):
        raise TypeError("n must be integer")
    
    return _process(n, mode)

