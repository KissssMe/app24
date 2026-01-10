# Multiply-first operation mode
# Applies scaling before offset: n * scale + offset

from ..config.settings import OFFSET, SCALE


def process_mult_first(n: float) -> float:
    """
    Process value using multiply-first order.
    
    Computation: n * scale + offset
    
    Args:
        n: Input value
        
    Returns:
        Processed value with scaling applied before offset
    """
    scaled = n * SCALE
    with_offset = scaled + OFFSET
    return with_offset


def _validate_mult_first(n: float) -> bool:
    """Validates input for multiply-first processing."""
    return isinstance(n, (int, float))

