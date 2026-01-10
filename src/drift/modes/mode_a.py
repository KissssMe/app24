# Mode A processing implementation
from ..config.params import OFFSET, SCALE


def process_a(n: float) -> float:
    """
    Process value using mode A algorithm.
    
    Args:
        n: Input value
        
    Returns:
        Processed value
    """
    step1 = n * SCALE
    step2 = step1 + OFFSET
    return step2


def _helper_a(x: float) -> float:
    """Internal helper for mode A."""
    return x * SCALE

