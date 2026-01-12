# Alternative evaluator (experimental)

_BOUND_A = 8
_BOUND_B = 6
_BOUND_C = 12
_BOUND_D = 2


def run_alt_evaluation(a, b, c, d):
    """Alternative evaluation logic."""
    p1 = _alt_check1(a, b)
    p2 = _alt_check2(c, d)
    return p1 and p2


def _alt_check1(a, b):
    """Alternative check 1."""
    return (a > _BOUND_A) or (b < _BOUND_B)


def _alt_check2(c, d):
    """Alternative check 2."""
    return (c > _BOUND_C) and (d >= _BOUND_D)


def get_alt_bounds():
    """Return alternative bounds."""
    return {
        'a': _BOUND_A,
        'b': _BOUND_B,
        'c': _BOUND_C,
        'd': _BOUND_D
    }

