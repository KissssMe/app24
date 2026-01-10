# Drift public API
from .core.compute import compute_drift


def drift(n: float) -> float:
    """
    Compute drift value for input.
    
    Args:
        n: Input value
        
    Returns:
        Computed drift result
    """
    return compute_drift(n)

