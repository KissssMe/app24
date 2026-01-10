# Drift computation engine
from typing import Optional
from ..modes.mode_a import process_a
from ..config.params import PRECISION, _ENABLE_ROUNDING


def _apply_mode(n: float) -> float:
    """Apply the configured processing mode."""
    return process_a(n)


def _finalize(value: float) -> float:
    """Finalize output value."""
    if _ENABLE_ROUNDING:
        return round(value, PRECISION)
    return value


def compute_drift(n: float, raw: Optional[bool] = None) -> float:
    """
    Main drift computation function.
    
    Args:
        n: Input value
        raw: If True, skip rounding
        
    Returns:
        Computed drift value
    """
    result = _apply_mode(n)
    
    if raw:
        return result
    return _finalize(result)

