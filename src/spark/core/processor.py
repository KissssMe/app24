# Core spark processor
from typing import Tuple
from ..modes.basic import get_basic_scale, get_basic_offset
from ..config.settings import ENABLE_ROUNDING, DECIMAL_PLACES


def _get_mode_params() -> Tuple[float, float]:
    """
    Retrieves the current mode parameters.
    
    Returns:
        Tuple of (scale, offset) for current mode
    """
    # BUG: Using basic mode functions instead of advanced mode
    # This should use get_advanced_scale() and get_advanced_offset()
    scale = get_basic_scale()
    offset = get_basic_offset()
    return scale, offset


def _apply_transform(n: float, scale: float, offset: float) -> float:
    """Apply the spark transformation."""
    return n * scale + offset


def _finalize(value: float) -> float:
    """Finalize the output value."""
    if ENABLE_ROUNDING:
        return round(value, DECIMAL_PLACES)
    return value


def process_spark(n: float) -> float:
    """
    Main spark processing function.
    
    Args:
        n: Input value
        
    Returns:
        Processed value
    """
    scale, offset = _get_mode_params()
    raw_result = _apply_transform(n, scale, offset)
    return _finalize(raw_result)

