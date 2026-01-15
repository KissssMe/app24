# Boundary rules B
from ..config.loader import _load_bounds


def get_alt_boundaries():
    """Get alternative boundary values."""
    return _load_bounds()


def get_simple():
    """Get simple boundaries."""
    return (25, 75)



