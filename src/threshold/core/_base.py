# Base functions
from ._handler import _handle_a


def _fetch_a():
    """Fetch A."""
    return _handle_a()


def _fetch_b():
    """Fetch B."""
    return _fetch_a() + 10


def _fetch_c():
    """Fetch C."""
    return _fetch_a() - 10


def _compute(x, y):
    """Compute."""
    return x + y


def _transform(v):
    """Transform."""
    return v



