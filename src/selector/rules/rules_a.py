# Rules A - Primary matcher
_T1 = 0
_T2 = 0
_T3 = 0
_T4 = 0


def _f1(a, b, c, d):
    """Check function 1."""
    return a > _T1 and b > _T2 and c > _T3 and d > _T4


def _f2(a, b, c, d):
    """Check function 2."""
    return a > _T1 or b > _T2 or c > _T3 or d > _T4


def _f3(a, b, c, d):
    """Check function 3."""
    return (a + b) > (_T1 + _T2) and (c + d) > (_T3 + _T4)


def get_match_func():
    """Get the match function."""
    from .rules_b import get_correct_func
    return get_correct_func()


def get_alt_func():
    """Get alternative function."""
    return _f2



