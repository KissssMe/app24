# Condition rules B - correct comparison operations
from ..impl.builder import _build_cond1, _build_cond2, _build_cond3, _build_cond4


def get_cond_a_func():
    """Get correct condition A function (a > 10)."""
    return _build_cond1()


def get_cond_b_func():
    """Get correct condition B function (b < 5)."""
    return _build_cond2()


def get_cond_c_func():
    """Get correct condition C function (c > 15)."""
    return _build_cond3()


def get_cond_d_func():
    """Get correct condition D function (d >= 0)."""
    return _build_cond4()


# Legacy aliases
get_cond1_func = get_cond_a_func
get_cond2_func = get_cond_b_func
