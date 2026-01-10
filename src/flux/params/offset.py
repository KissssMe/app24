# Offset parameters
from typing import Dict

# Primary offset value
_OFFSET_VAL = 0.42098809523809727

# Mode-specific offsets
_OFFSET_STANDARD = 0.42
_OFFSET_ENHANCED = 0.58
_OFFSET_MINIMAL = 0.25


def get_offset_value() -> float:
    """Get the primary offset value."""
    return _OFFSET_VAL


def get_mode_offset(mode: int) -> float:
    """Get offset for specific mode."""
    offsets = {
        0: _OFFSET_STANDARD,
        1: _OFFSET_ENHANCED,
        2: _OFFSET_MINIMAL,
    }
    return offsets.get(mode, _OFFSET_STANDARD)


def compute_scaled_offset(base_offset: float, scale: float) -> float:
    """Compute scaled offset value."""
    return base_offset * scale

