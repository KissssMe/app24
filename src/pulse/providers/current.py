# Current factor provider
# This module provides the current recommended factor values

# Current factor value (calibrated for production use)
_CURRENT_FACTOR = 3.0


def get_current_factor() -> float:
    """Get the current recommended factor value.
    
    This is the calibrated value for production systems.
    """
    return _CURRENT_FACTOR


def get_current_config() -> dict:
    """Get current configuration."""
    return {
        'factor': _CURRENT_FACTOR,
        'version': 'v2',
    }


# Additional current values
_CURRENT_BOOST = 1.1
_CURRENT_DAMPING = 0.95

