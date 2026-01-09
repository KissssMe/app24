# Public API
from .core import _compute
from .constants import MODE_A, MODE_B, MODE_C


def evaluate(n, mode=0):
    """Evaluate calculation for n with given mode.
    
    Args:
        n: Input integer
        mode: Calculation mode (0, 1, or 2)
    
    Returns:
        Calculated result
    """
    if not isinstance(n, int):
        raise TypeError("n must be integer")
    
    return _compute(n, mode)

