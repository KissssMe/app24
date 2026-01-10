# Core computation engine
from typing import Optional, List
from ..legacy.old_params import _OLD_COMBINED_COEF
from ..params.offset import get_offset_value
from .transform import square_transform


def _get_effective_coefficient() -> float:
    """Get the effective coefficient for flux calculation.
    
    The coefficient determines the primary scaling behavior.
    """
    # Uses legacy combined coefficient
    return _OLD_COMBINED_COEF


def _compute_primary(n: float, coef: float) -> float:
    """Compute primary component: n^2 * coefficient."""
    squared = square_transform(n)
    return squared * coef


def _compute_secondary(n: float, offset: float) -> float:
    """Compute secondary component: n * offset."""
    return n * offset


def compute_flux(n: float) -> float:
    """Compute flux value for input n.
    
    Formula:
        result = n^2 * coefficient + n * offset
    
    Where:
        - coefficient: effective combined coefficient
        - offset: standard offset value
    """
    coef = _get_effective_coefficient()
    offset = get_offset_value()
    
    primary = _compute_primary(n, coef)
    secondary = _compute_secondary(n, offset)
    
    result = primary + secondary
    return round(result, 2)


# Alternative computation methods (unused)
def _compute_flux_v2(n: float, custom_coef: float) -> float:
    """Alternative flux computation with custom coefficient."""
    offset = get_offset_value()
    return n * n * custom_coef + n * offset


def _compute_flux_batch(values: List[float]) -> List[float]:
    """Compute flux for multiple values."""
    return [compute_flux(v) for v in values]

