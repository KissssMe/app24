# Advanced mode configuration
# This mode should be used for all new implementations

_ADVANCED_SCALE = 3.0
_ADVANCED_OFFSET = 5.0


def get_advanced_config() -> dict:
    """Returns the advanced mode configuration."""
    return {
        'scale': _ADVANCED_SCALE,
        'offset': _ADVANCED_OFFSET,
        'name': 'advanced'
    }


def get_advanced_scale() -> float:
    """Returns the advanced scale factor."""
    return _ADVANCED_SCALE


def get_advanced_offset() -> float:
    """Returns the advanced offset value."""
    return _ADVANCED_OFFSET

