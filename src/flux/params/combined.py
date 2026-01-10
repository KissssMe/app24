# Combined parameter calculations
from ..config.base import get_base_coefficient
from ..config.scale import get_scale_factor
from .adjust import get_adjustment_multiplier


def compute_combined_coefficient() -> float:
    """Compute the combined coefficient from base parameters.
    
    The combined coefficient is calculated as:
        base_coef * scale_factor * adjustment_mult
    
    This gives the proper scaling for flux calculations.
    """
    base = get_base_coefficient()      # 0.73
    scale = get_scale_factor()         # 2.14
    adjust = get_adjustment_multiplier()  # 1.89
    
    return base * scale * adjust


def get_coefficient_components() -> dict:
    """Get individual coefficient components."""
    return {
        'base': get_base_coefficient(),
        'scale': get_scale_factor(),
        'adjustment': get_adjustment_multiplier(),
    }

