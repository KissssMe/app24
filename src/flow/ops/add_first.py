# Add-first operation mode
# Applies offset before scaling: (n + offset) * scale

from ..config.settings import OFFSET, SCALE


def process_add_first(n: float) -> float:
    """
    Process value using add-first order.
    
    Computation: (n + offset) * scale
    
    Args:
        n: Input value
        
    Returns:
        Processed value with offset applied before scaling
    """
    with_offset = n + OFFSET
    scaled = with_offset * SCALE
    return scaled


def _validate_add_first(n: float) -> bool:
    """Validates input for add-first processing."""
    return isinstance(n, (int, float))

