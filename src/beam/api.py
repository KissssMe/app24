# Beam public API
from .core.engine import compute_beam


def beam(n: float) -> float:
    """
    Compute beam value for input.
    
    Args:
        n: Input value
        
    Returns:
        Computed beam result
    """
    return compute_beam(n)

