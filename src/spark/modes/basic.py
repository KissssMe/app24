# Basic mode configuration
# This mode is for backward compatibility with legacy systems

_BASIC_SCALE = 2.0
_BASIC_OFFSET = 5.0


def get_basic_config() -> dict:
    """Returns the basic mode configuration."""
    return {
        'scale': _BASIC_SCALE,
        'offset': _BASIC_OFFSET,
        'name': 'basic'
    }


def get_basic_scale() -> float:
    """Returns the basic scale factor."""
    return _BASIC_SCALE


def get_basic_offset() -> float:
    """Returns the basic offset value."""
    return _BASIC_OFFSET

