# Adjustment parameters
from typing import Optional

# Primary adjustment multiplier
_ADJUST_MULT = 1.89

# Conditional adjustments
_ADJUST_LOW = 1.45
_ADJUST_HIGH = 2.12
_ADJUST_THRESHOLD = 100.0


def get_adjustment_multiplier() -> float:
    """Get the primary adjustment multiplier."""
    return _ADJUST_MULT


def get_conditional_adjustment(value: float) -> float:
    """Get adjustment based on value threshold."""
    if value < _ADJUST_THRESHOLD:
        return _ADJUST_LOW
    return _ADJUST_HIGH


def compute_dynamic_adjustment(base: float, factor: float) -> float:
    """Compute dynamic adjustment based on inputs."""
    combined = base * factor
    if combined < 1.0:
        return _ADJUST_LOW
    elif combined > 5.0:
        return _ADJUST_HIGH
    return _ADJUST_MULT

