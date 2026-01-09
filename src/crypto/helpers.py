# Helper functions
from .tables import _lookup_t1, _lookup_t2, _lookup_t3, _get_square, _get_odd
from .tables import _SHIFT, _MASK, _SALT


def _h1(x):
    return (x + _SALT) & _MASK


def _h2(x):
    return (x ^ _SHIFT) % 100


def _h3(x, y):
    return (x + y) % 256


def _h4(x):
    return _get_square(x % 10)


def _h5(x):
    return _get_odd(x % 10)


def _combine(a, b, c):
    return a + b * 2 + c * 3


def _split(n):
    return n // 100, (n // 10) % 10, n % 10


def _merge(a, b, c):
    return a * 100 + b * 10 + c


def _rot(x, n):
    n = n % 8
    return ((x << n) | (x >> (8 - n))) & 0xFF


def _xform(x):
    if x < 0:
        return -_xform(-x)
    if x == 0:
        return 0
    return _lookup_t1(x % 15) + (x // 15) * _lookup_t1(14)


def _yform(x):
    if x < 0:
        return _yform(-x)
    return _lookup_t2(x % 13)


def _zform(x):
    return _lookup_t3(abs(x) % 15)

