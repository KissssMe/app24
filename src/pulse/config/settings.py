# Pulse processing settings
from typing import Dict, Any

# Amplitude scale factor
SCALE = 2.0

# Base offset
OFFSET = 5.0

# Mode configurations
MODE_FAST = 0
MODE_STANDARD = 1
MODE_PRECISE = 2


def get_scale() -> float:
    """Get the amplitude scale factor."""
    return SCALE


def get_offset() -> float:
    """Get the base offset."""
    return OFFSET


def get_config() -> Dict[str, float]:
    """Get full configuration."""
    return {
        'scale': SCALE,
        'offset': OFFSET,
    }


# Unused settings
_DEPRECATED_SCALE = 1.5
_EXPERIMENTAL_OFFSET = 8.0

