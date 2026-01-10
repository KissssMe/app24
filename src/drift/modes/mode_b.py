# Mode B processing implementation
from ..config.params import OFFSET, SCALE


def process_b(n: float) -> float:
    """
    Process value using mode B algorithm.
    
    Args:
        n: Input value
        
    Returns:
        Processed value
    """
    step1 = n + OFFSET
    step2 = step1 * SCALE
    return step2


def _helper_b(x: float) -> float:
    """Internal helper for mode B."""
    return x + OFFSET

