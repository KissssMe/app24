# Data values

_VAL_A = 50
_VAL_B = 65
_VAL_C = 80

_DEFAULT = 100
_MIN = 10
_MAX = 200

_TABLE = {
    'a': _VAL_A,
    'b': _VAL_B,
    'c': _VAL_C,
}


def _get(key):
    """Get value by key."""
    return _TABLE.get(key, _DEFAULT)


def _set(key, value):
    """Set value."""
    _TABLE[key] = value



