# Configuration parameters

_THRESHOLD_VAL = 50
_THRESHOLD_ALT = 60
_THRESHOLD_MIN = 40

_MODE_A = 1
_MODE_B = 2


def _get_val_a():
    """Get value A."""
    return _THRESHOLD_VAL


def _get_val_b():
    """Get value B."""
    return _THRESHOLD_ALT


def _get_val_c():
    """Get value C."""
    return _THRESHOLD_MIN


def _apply_mode(v, m):
    """Apply mode."""
    if m == _MODE_A:
        return v
    return v * 2



