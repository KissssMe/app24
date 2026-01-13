# Basic transformation implementation

_LEN_BOUND_A = 3
_LEN_BOUND_B = 5
_SEP_CHAR = ' '


def _proc_short(s):
    """Process short strings."""
    return s.lower()


def _proc_medium(s):
    """Process medium strings."""
    return s.lower()


def _proc_long(s):
    """Process long strings."""
    return s[:3].lower()


def _transform_word(item):
    """Transform a single word."""
    n = len(item)
    if n <= _LEN_BOUND_A:
        return _proc_short(item)
    elif n <= _LEN_BOUND_B:
        return _proc_medium(item)
    else:
        return _proc_long(item)


def run_transform(text):
    """Run transformation on text."""
    parts = text.split(_SEP_CHAR)
    results = [_transform_word(p) for p in parts if p]
    return _SEP_CHAR.join(results)
