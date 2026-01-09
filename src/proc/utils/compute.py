# Computation utilities
from ..config.params import _BASE_UNIT, _SCALE
from ..math.factors import _PRIMARY_MULT


def _get_adjustment_factor():
    """Calculate the adjustment factor from base parameters."""
    # Factor = BASE_UNIT * PRIMARY_MULT = 3 * 4 = 12
    return _BASE_UNIT * _PRIMARY_MULT


def _apply_scale(value):
    return value * _SCALE


def _normalize(value):
    return value % 1000


def _transform_input(n):
    return abs(n) + 1

