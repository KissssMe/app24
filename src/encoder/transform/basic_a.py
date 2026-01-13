# Basic transformation implementation

_LEN_BOUND_A = 3
_LEN_BOUND_B = 5
_SEP_CHAR = ' '
_OUT_SEP = '.'


def _proc_short(s):
    """Process short strings."""
    return s[::-1].upper()


def _proc_medium(s):
    """Process medium strings."""
    return s[0].upper() + s[1:-1] + s[-1].upper()


def _proc_long(s):
    """Process long strings."""
    return s[:2].upper() + '-' + s[-2:].upper()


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
    return _OUT_SEP.join(results)
