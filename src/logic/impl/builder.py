# Checker builder - condition function builders
from .factory import _create_cond_func


def _build_cond1():
    """Build condition 1 function (greater than)."""
    return _create_cond_func('gt', 10)


def _build_cond2():
    """Build condition 2 function (less than)."""
    return _create_cond_func('lt', 5)


def _build_cond3():
    """Build condition 3 function (greater than)."""
    return _create_cond_func('gt', 15)


def _build_cond4():
    """Build condition 4 function (greater or equal)."""
    return _create_cond_func('ge', 0)


def _build_simple():
    """Build simple checker."""
    return lambda x: x > 0


def _build_complex():
    """Build complex checker."""
    return lambda a, b, c, d: a > 0 and b > 0 and c > 0 and d > 0
