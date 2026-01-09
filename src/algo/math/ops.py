# Mathematical operations
from ..config.settings import _RATIO_A, _RATIO_B, _DECIMAL_PLACES


def _op_add(a, b):
    return a + b


def _op_mul(a, b):
    return a * b


def _op_div(a, b):
    if b == 0:
        return 0.0
    return a / b


def _get_scale_factor():
    """Scale factor derived from ratios."""
    return _RATIO_A * _RATIO_B  # = 1.7 * 2.3 = 3.91


def _get_offset():
    """Offset value."""
    return _RATIO_B - _RATIO_A  # = 2.3 - 1.7 = 0.6


def _round_result(value):
    """Round to configured precision."""
    return round(value, _DECIMAL_PLACES)

