# Core processor
from ..config.values import get_coeff_a
from ..math.offsets import calculate_offset


def _compute_base(n):
    c = get_coeff_a()
    return n * c


def _compute_adjustment(n):
    return calculate_offset(n)


def process_value(n):
    base = _compute_base(n)
    adj = _compute_adjustment(n)
    return base + adj



