# Flow public API
from .core.engine import compute_flow


def flow(n: float) -> float:
    """
    Compute flow value for input.
    
    Args:
        n: Input value
        
    Returns:
        Computed flow result
    """
    return compute_flow(n)

