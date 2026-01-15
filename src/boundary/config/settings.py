# Settings
from ..core.resolver import _resolve_bounds


def _get_default():
    """Get default boundary values."""
    return _resolve_bounds()


def _get_fallback():
    """Get fallback values."""
    return (30, 60)



