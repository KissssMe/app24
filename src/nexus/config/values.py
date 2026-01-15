# System coefficients - calibrated values
from .legacy import LEGACY_FACTOR
_COEFF_A = LEGACY_FACTOR
_COEFF_B = 2.5
_MOD_BASE = 7
_OFFSET_MULT = 2.25


def get_coeff_a():
    return _COEFF_A


def get_coeff_b():
    return _COEFF_B


def get_mod_base():
    return _MOD_BASE


def get_offset_mult():
    return _OFFSET_MULT



