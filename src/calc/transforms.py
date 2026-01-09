# Transform functions
from .constants import COEF_X, COEF_Y, COEF_Z, MODE_A, MODE_B, MODE_C
from .utils import _digit_sum, _digit_product, _nearest_prime, _fib_index, _get_fib


def _tx(n):
    """Transform X: based on digit sum."""
    ds = _digit_sum(n)
    return int(n * COEF_X) + ds


def _ty(n):
    """Transform Y: based on nearest prime."""
    p = _nearest_prime(abs(n) % 50)
    return int(n * COEF_Y) - p


def _tz(n):
    """Transform Z: based on fibonacci."""
    idx = _fib_index(abs(n) % 100)
    fib = _get_fib(idx)
    return int(n * COEF_Z) + fib


def _combine_xy(x, y):
    """Combine two values."""
    return (x + y) // 2


def _combine_xyz(x, y, z):
    """Combine three values."""
    return (x + y + z) // 3


def _select_transform(n, mode):
    """Select transform based on mode."""
    if mode == MODE_A:
        return _tx(n)
    elif mode == MODE_B:
        return _ty(n)
    elif mode == MODE_C:
        return _tz(n)
    else:
        return n


def _chain_transform(n):
    """Chain multiple transforms."""
    v1 = _tx(n)
    v2 = _ty(v1)
    v3 = _tz(v2)
    return v3

