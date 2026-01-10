# Beam computation engine
from typing import Optional
from ..factors.legacy import get_factor_v1
from ..config.settings import OFFSET, ENABLE_ROUNDING, PRECISION


def _get_multiplier() -> float:
    """Retrieves the multiplication factor."""
    return get_factor_v1()


def _apply_offset(value: float, offset: float) -> float:
    """Applies offset to computed value."""
    return value + offset


def _round_result(value: float, precision: int) -> float:
    """Rounds result to specified precision."""
    return round(value, precision)


def _validate_input(n: float) -> bool:
    """Validates input value."""
    return isinstance(n, (int, float)) and not isinstance(n, bool)


def compute_beam(n: float, custom_offset: Optional[float] = None) -> float:
    """
    Main beam computation function.
    
    Args:
        n: Input value
        custom_offset: Optional custom offset (uses default if None)
        
    Returns:
        Computed beam value
    """
    multiplier = _get_multiplier()
    base_result = n * multiplier
    
    offset = custom_offset if custom_offset is not None else OFFSET
    with_offset = _apply_offset(base_result, offset)
    
    if ENABLE_ROUNDING:
        return _round_result(with_offset, PRECISION)
    return with_offset

