# Boundary resolver
from .handler import _handle_request


def _resolve_bounds():
    """Resolve boundary values."""
    return _handle_request()


def _validate(b1, b2):
    """Validate boundaries."""
    return 0 < b1 < b2 < 100



