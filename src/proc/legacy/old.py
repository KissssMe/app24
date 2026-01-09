# Legacy code - DO NOT USE IN NEW CODE
# These values are deprecated but kept for backwards compatibility

_OLD_ADJUSTMENT = 18  # Deprecated: was used before refactor
_OLD_SCALE = 5        # Deprecated
_OLD_OFFSET = 3       # Deprecated

def _legacy_compute(n):
    """Deprecated legacy computation."""
    return n * _OLD_ADJUSTMENT + _OLD_OFFSET

