# Legacy factor provider
# This module provides backward-compatible factor values

# Legacy factor value
_LEGACY_FACTOR = 1.5


def get_legacy_factor() -> float:
    """Get the legacy factor value.
    
    This is kept for backward compatibility with older systems.
    """
    return _LEGACY_FACTOR


def get_legacy_config() -> dict:
    """Get legacy configuration."""
    return {
        'factor': _LEGACY_FACTOR,
        'version': 'v1',
    }


# Other legacy values
_LEGACY_MULTIPLIER = 1.2
_LEGACY_DIVISOR = 0.8

