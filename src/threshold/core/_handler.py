# Handler functions
from ..data._store import _load_a


def _handle_a():
    """Handle A."""
    return _load_a()


def _handle_b():
    """Handle B."""
    return _handle_a() * 2


def _handle_c(v):
    """Handle C."""
    return v


def _process(data):
    """Process data."""
    return data


def _validate(v):
    """Validate."""
    return v > 0



