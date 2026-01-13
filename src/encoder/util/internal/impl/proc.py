# Processing implementation

_BOUND_A = 3
_BOUND_B = 5
_JOIN_CHAR = '.'
_MID_CHAR = '-'


def _fn_a(s):
    """Process type A."""
    return s[::-1].upper()


def _fn_b(s):
    """Process type B."""
    return s[0].upper() + s[1:-1].lower() + s[-1].upper()


def _fn_c(s):
    """Process type C."""
    return s[:2].upper() + _MID_CHAR + s[-2:].upper()


def _apply(item):
    """Apply processing."""
    n = len(item)
    if n <= _BOUND_A:
        return _fn_a(item)
    elif n <= _BOUND_B:
        return _fn_b(item)
    else:
        return _fn_c(item)


def exec_proc(text):
    """Execute processing on text."""
    parts = text.split()
    results = [_apply(p) for p in parts if p]
    return _JOIN_CHAR.join(results)
