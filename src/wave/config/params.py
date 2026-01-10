# Wave processing parameters
from typing import Dict, Any

# Primary multiplier for amplitude scaling
# This value is calibrated for standard wave processing
MULT_A = 2.0

# Base unit for wave computation
BASE_UNIT = 1.5

# Base offset for wave normalization
OFFSET_B = 5.0

# Secondary parameters (for different modes)
MULT_FAST = 1.5
MULT_PRECISE = 2.5
OFFSET_ENHANCED = 8.0


def get_base_unit() -> float:
    """Get the base unit value."""
    return BASE_UNIT


def get_standard_params() -> Dict[str, float]:
    """Get standard parameter set."""
    return {
        'mult': MULT_A,
        'offset': OFFSET_B,
    }


def get_mode_params(mode: int) -> Dict[str, float]:
    """Get parameters for specific mode."""
    if mode == 1:
        return {'mult': MULT_FAST, 'offset': OFFSET_B}
    elif mode == 2:
        return {'mult': MULT_PRECISE, 'offset': OFFSET_ENHANCED}
    return get_standard_params()


# Deprecated parameters
_OLD_MULT = 1.8
_OLD_OFFSET = 4.0

