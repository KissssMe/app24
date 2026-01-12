# Condition rules B
from ..impl.builder import _build_checker


def _g1(a, b, c, d):
    """Alternative check 1."""
    return a > 10 or b > 10


def _g2(a, b, c, d):
    """Alternative check 2."""
    return c > 15 and d > 15


def get_alt_func():
    """Get alternative checker function."""
    return _build_checker()


def get_simple_func():
    """Get simple checker."""
    return _g1
