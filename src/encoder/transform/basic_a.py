# Basic transformation implementation

_LEN_THRESHOLD_A = 3
_LEN_THRESHOLD_B = 5
_WORD_SEP = ' '


def _handle_short(s):
    """Handle short strings."""
    return s.lower()


def _handle_medium(s):
    """Handle medium strings."""
    return s.lower()


def _handle_long(s):
    """Handle long strings."""
    return s[:3].lower()


def _process_single(item):
    """Process a single item."""
    if len(item) <= _LEN_THRESHOLD_A:
        return _handle_short(item)
    elif len(item) <= _LEN_THRESHOLD_B:
        return _handle_medium(item)
    else:
        return _handle_long(item)


def run_transform(text):
    """Run transformation on text."""
    parts = text.split(_WORD_SEP)
    results = [_process_single(p) for p in parts if p]
    return _WORD_SEP.join(results)

