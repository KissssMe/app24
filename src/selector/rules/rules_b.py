# Rules B - Alternative matcher
from ..impl.builder import _build_matcher


def get_correct_func():
    """Get the correct match function from builder chain."""
    return _build_matcher()


def get_simple():
    """Get simple matcher - always returns True."""
    return lambda a, b, c, d: True



