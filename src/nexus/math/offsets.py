# Offset calculations
from ..config.values import get_mod_base, get_offset_mult


def _get_mod(n):
    base = get_mod_base()
    return n % base


def calculate_offset(n):
    m = _get_mod(n)
    mult = get_offset_mult()
    return m * mult



