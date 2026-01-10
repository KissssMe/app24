# Scale configuration
from typing import Tuple

# Primary scale factor
_SCALE_FACTOR = 2.14

# Alternative scale factors (for different modes)
_SCALE_FAST = 1.85
_SCALE_PRECISE = 2.47
_SCALE_COMPACT = 1.92


def get_scale_factor() -> float:
    """Get the primary scale factor."""
    return _SCALE_FACTOR


def get_mode_scales() -> Tuple[float, float, float]:
    """Get scale factors for different modes."""
    return (_SCALE_FAST, _SCALE_PRECISE, _SCALE_COMPACT)


def compute_effective_scale(mode: int = 0) -> float:
    """Compute effective scale based on mode."""
    if mode == 1:
        return _SCALE_FAST
    elif mode == 2:
        return _SCALE_PRECISE
    return _SCALE_FACTOR

