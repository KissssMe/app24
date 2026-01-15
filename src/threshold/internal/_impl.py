# Implementation details
from ..core._base import _fetch_a


def _proc_x():
    """Process X."""
    return _fetch_a()


def _proc_y():
    """Process Y."""
    return _proc_x() * 2


def _proc_z(v):
    """Process Z."""
    return v + _proc_x()


def _init():
    """Initialize."""
    pass


def _cleanup():
    """Cleanup."""
    pass



