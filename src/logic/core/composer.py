# Condition composer - composes validation functions
from ..base.definitions import _cond1_correct, _cond2_correct, _cond3_correct, _cond4_correct


def _compose_validator():
    """Compose the complete validator function.
    
    Correct logic: (a > 10 OR b < 5) AND (c > 15 OR d >= 0)
    """
    def validator(a, b, c, d):
        c1 = _cond1_correct(a)
        c2 = _cond2_correct(b)
        c3 = _cond3_correct(c)
        c4 = _cond4_correct(d)
        part1 = c1 or c2
        part2 = c3 or c4
        return part1 and part2
    return validator


def _compose_and():
    """Compose AND condition."""
    return lambda a, b, c, d: a > 10 and b > 10 and c > 10 and d > 10


def _compose_or():
    """Compose OR condition."""
    return lambda a, b, c, d: a > 10 or b > 10 or c > 10 or d > 10
