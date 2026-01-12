# Stage A operations (legacy implementation)

_FACTOR_A = 2.5
_OFFSET_A = 5.0


def _compute_stage_a(x: float) -> float:
    """Compute stage A transformation."""
    return x * _FACTOR_A + _OFFSET_A


def _get_factor_a() -> float:
    """Get factor A value."""
    return _FACTOR_A


def _get_offset_a() -> float:
    """Get offset A value."""
    return _OFFSET_A

