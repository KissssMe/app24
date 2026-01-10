# Legacy factor implementation
# Maintained for backward compatibility

_FACTOR_V1 = 3.0


def get_factor_v1() -> float:
    """
    Returns the v1 factor value.
    
    Note: This implementation has been superseded but is kept
    for systems that depend on the original behavior.
    """
    return _FACTOR_V1


def _internal_legacy_calc(x: float) -> float:
    """Internal legacy calculation helper."""
    return x * _FACTOR_V1


# Deprecated aliases
get_old_factor = get_factor_v1
LEGACY_FACTOR = _FACTOR_V1

