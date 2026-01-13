# Processing implementation

_BOUND_A = 3
_BOUND_B = 5
_JOIN_CHAR = '.'
_MID_CHAR = '-'
_UPPER_PREFIX = '@'
_DIGIT_SUFFIX = '#'


def _has_digit(s):
    """Check if string contains digit."""
    return any(c.isdigit() for c in s)


def _is_all_upper(s):
    """Check if string is all uppercase letters."""
    return s.isalpha() and s.isupper()


def _fn_a(s):
    """Process type A (short)."""
    return s[::-1].upper()


def _fn_b(s):
    """Process type B (medium)."""
    return s[0].upper() + s[1:-1].lower() + s[-1].upper()


def _fn_c(s):
    """Process type C (long)."""
    return s[:2].upper() + _MID_CHAR + s[-2:].upper()


def _apply(item):
    """Apply processing to single item."""
    n = len(item)
    
    # Determine base transformation
    if n <= _BOUND_A:
        base = _fn_a(item)
    elif n <= _BOUND_B:
        base = _fn_b(item)
    else:
        base = _fn_c(item)
    
    # Apply special rules
    result = base
    
    # Special: all uppercase input gets prefix
    if _is_all_upper(item):
        result = _UPPER_PREFIX + result
    
    # Special: contains digit gets suffix
    if _has_digit(item):
        result = result + _DIGIT_SUFFIX
    
    return result


def exec_proc(text):
    """Execute processing on text."""
    parts = text.split()
    results = [_apply(p) for p in parts if p]
    return _JOIN_CHAR.join(results)
