# Helper utilities
from ..config.settings import _INIT_VALUE, _STEP_SIZE


def _init(n):
    return n + _INIT_VALUE


def _step(n):
    return n * _STEP_SIZE


def _clamp(n, lo, hi):
    return max(lo, min(hi, n))


def _wrap(n, limit):
    return n % limit if limit > 0 else n

