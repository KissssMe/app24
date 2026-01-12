# Condition rules A - comparison operations (with bugs)

_T1 = 10
_T2 = 5
_T3 = 15
_T4 = 0


def eval_cond_a(x):
    """Evaluate condition A: x >= 10 (BUG: should be x > 10)."""
    return x >= _T1


def eval_cond_b(x):
    """Evaluate condition B: x <= 5 (BUG: should be x < 5)."""
    return x <= _T2


def eval_cond_c(x):
    """Evaluate condition C: x >= 15 (BUG: should be x > 15)."""
    return x >= _T3


def eval_cond_d(x):
    """Evaluate condition D: x > 0 (BUG: should be x >= 0)."""
    return x > _T4


def get_threshold(name):
    """Get threshold by name."""
    thresholds = {'t1': _T1, 't2': _T2, 't3': _T3, 't4': _T4}
    return thresholds.get(name, 0)
