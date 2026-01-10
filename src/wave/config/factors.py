# Factor configuration for wave processing
from typing import Tuple

# Base scaling factor
FACTOR_SCALE = 2.0

# Alternative factors for different modes
FACTOR_FAST = 1.5
FACTOR_PRECISE = 2.5


def get_factor_scale() -> float:
    """Get the primary factor scale."""
    return FACTOR_SCALE


def get_mode_factor(mode: int) -> float:
    """Get factor for specific mode."""
    if mode == 1:
        return FACTOR_FAST
    elif mode == 2:
        return FACTOR_PRECISE
    return FACTOR_SCALE


# Deprecated factors
_OLD_FACTOR = 1.8
_LEGACY_FACTOR = 1.6

