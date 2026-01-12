# Stage B operations (legacy implementation)

_FACTOR_B = 1.5


def _compute_stage_b(x: float) -> float:
    """Compute stage B transformation."""
    return x * _FACTOR_B


def _get_factor_b() -> float:
    """Get factor B value."""
    return _FACTOR_B

