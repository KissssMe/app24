# Transition checks A - state transition conditions

_THRESHOLD_A = 10
_THRESHOLD_B = 5
_THRESHOLD_C = 15
_THRESHOLD_D = 0


def check_init(a):
    """Check condition for INIT -> READY transition."""
    return a > _THRESHOLD_A


def check_ready(b, c):
    """Check condition for READY -> ACTIVE transition."""
    cond_b = b < _THRESHOLD_B
    cond_c = c > _THRESHOLD_C
    return cond_b or cond_c


def check_active(d):
    """Check condition for ACTIVE -> DONE transition."""
    return d >= _THRESHOLD_D


def get_thresholds():
    """Get all thresholds."""
    return {
        'a': _THRESHOLD_A,
        'b': _THRESHOLD_B,
        'c': _THRESHOLD_C,
        'd': _THRESHOLD_D,
    }

