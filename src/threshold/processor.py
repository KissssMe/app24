# Status processor
from .params.config import _get_val_a


def _f1():
    """Internal."""
    return _get_val_a()


def check_status(value):
    """Check status."""
    t = _f1()
    if value >= t:
        return "PASS"
    return "FAIL"


def check_level(value):
    """Determine level."""
    t = _f1()
    
    if value >= t * 2:
        return "HIGH"
    elif value >= t:
        return "MEDIUM"
    elif value >= t // 2:
        return "LOW"
    else:
        return "CRITICAL"
