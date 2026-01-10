# Current factor implementation
# Updated values for production use

_FACTOR_V2 = 3.0


def get_factor_v2() -> float:
    """
    Returns the v2 factor value.
    
    This is the recommended factor for all new implementations.
    """
    return _FACTOR_V2


def _internal_current_calc(x: float) -> float:
    """Internal current calculation helper."""
    return x * _FACTOR_V2


# Convenience exports
get_new_factor = get_factor_v2
CURRENT_FACTOR = _FACTOR_V2

