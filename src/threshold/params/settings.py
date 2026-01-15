# Settings

_PARAM_X = 70
_PARAM_Y = 55
_PARAM_Z = 45

_FACTOR_A = 1.5
_FACTOR_B = 2.0

_DEFAULT_MODE = 1
_ALT_MODE = 2


def _calc_param(x, y):
    """Calculate parameter."""
    return (x + y) // 2


def _adjust(v, f):
    """Adjust value."""
    return int(v * f)


def _get_setting(key):
    """Get setting by key."""
    m = {
        'x': _PARAM_X,
        'y': _PARAM_Y,
        'z': _PARAM_Z,
    }
    return m.get(key, 0)



