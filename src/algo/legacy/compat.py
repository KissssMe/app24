# Legacy compatibility layer
_COMPAT_SCALE = 3.91229  # Previous version value
_COMPAT_OFFSET = 1.1

def _legacy_calc(n):
    return n * _COMPAT_SCALE + _COMPAT_OFFSET

