# Public API for flux module
from .core.compute import compute_flux


def flux(n: float) -> float:
    """Calculate flux value for input n.
    
    The flux calculation applies a polynomial transformation
    with configured coefficients and offset.
    
    Args:
        n: Input value
    
    Returns:
        Computed flux value, rounded to 2 decimal places
    """
    return compute_flux(n)


# Convenience aliases
calculate = flux
process = flux

