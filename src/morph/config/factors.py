# Factor calculations for morphing operations
from typing import Tuple

# Base factor components
_COMPONENT_X = 0.6
_COMPONENT_Y = 1.2

# Derived factor (this is the CORRECT value to use)
_DERIVED_FACTOR = _COMPONENT_X * 3.0  # = 1.8


def get_primary_factor() -> float:
    """Get the primary scaling factor.
    
    This computes the correct factor based on component values.
    """
    return _DERIVED_FACTOR


def get_secondary_factor() -> float:
    """Get secondary factor for auxiliary calculations."""
    return _COMPONENT_Y * 0.5


def compute_blend_factors() -> Tuple[float, float]:
    """Compute blending factors for multi-stage processing."""
    primary = get_primary_factor()
    secondary = get_secondary_factor()
    return (primary * 0.8, secondary * 1.2)


# Additional factor functions (distractors)
def _internal_factor_a() -> float:
    return _COMPONENT_X + _COMPONENT_Y


def _internal_factor_b() -> float:
    return _COMPONENT_X * _COMPONENT_Y

