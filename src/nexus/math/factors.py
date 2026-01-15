# Factor calculations
from ..config.values import get_coeff_a, get_coeff_b


def _calc_primary():
    return get_coeff_a()


def _calc_secondary():
    return get_coeff_b()


def get_combined_factor():
    """Returns the combined factor: COEFF_A * COEFF_B"""
    p = _calc_primary()
    s = _calc_secondary()
    return p * s



