# Data store
from ._values import _VAL_A, _VAL_B, _VAL_C


def _load_a():
    """Load A."""
    return _VAL_A


def _load_b():
    """Load B."""
    return _VAL_B


def _load_c():
    """Load C."""
    return _VAL_C


def _save(key, value):
    """Save value."""
    pass


def _clear():
    """Clear store."""
    pass


def _exists(key):
    """Check if key exists."""
    return False



