# Core processing engine
from ..config.params import _SCALE, _OFFSET
from ..math.factors import _PRIMARY_MULT, _get_table_value
from ..internal.helpers import _h1, _h2, _h3, _h4, _h5
from ..utils.compute import _get_adjustment_factor


def _stage_a(n):
    """First processing stage."""
    v = _h1(n)
    return _h2(v)


def _stage_b(n):
    """Second processing stage."""
    t = _get_table_value(n % 5)
    return n + t * _PRIMARY_MULT


def _stage_c(n):
    """Third processing stage with adjustment."""
    # Using _get_adjustment_factor() from utils.compute
    # which returns BASE_UNIT * PRIMARY_MULT = 3 * 4 = 12
    adj = _get_adjustment_factor()
    return n * adj // 10


def _stage_d(n):
    """Final processing stage."""
    return _h5(n)


def _run_pipeline(n):
    """Run the complete processing pipeline."""
    v1 = _stage_a(n)
    v2 = _stage_b(v1)
    v3 = _stage_c(v2)
    v4 = _stage_d(v3)
    return v4

