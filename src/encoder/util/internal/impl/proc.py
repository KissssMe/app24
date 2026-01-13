# Internal processing - correct implementation

_SEP = '.'
_T1 = 3
_T2 = 6


def _handle_a(w):
    """Handle type A words."""
    return w.upper()


def _handle_b(w):
    """Handle type B words."""
    return w.capitalize()


def _handle_c(w):
    """Handle type C words."""
    return w[:3].upper() + w[-3:].lower()


def transform_w(w):
    """Transform single word."""
    if not w:
        return ''
    n = len(w)
    if n <= _T1:
        return _handle_a(w)
    elif n <= _T2:
        return _handle_b(w)
    else:
        return _handle_c(w)


def run_encode(txt):
    """Run encoding on text."""
    if not txt:
        return ''
    parts = txt.split()
    results = [transform_w(p) for p in parts]
    return _SEP.join(results)

