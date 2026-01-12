# Condition rules A

_T1 = 10
_T2 = 5
_T3 = 15
_T4 = 7


def _f1(a, b, c, d):
    """Check mode 1."""
    return a > 0 and b > 0 and c > 0 and d > 0


def _f2(a, b, c, d):
    """Check mode 2."""
    return a > _T1 and b > _T1


def _f3(a, b, c, d):
    """Check mode 3."""
    return c > _T3 or d > _T3


def _f4(a, b, c, d):
    """Check mode 4."""
    return a > _T1 or c > _T3 or d >= _T4


def get_check_func():
    """Get the checker function."""
    return _f4


def get_threshold():
    """Get threshold."""
    return _T1
