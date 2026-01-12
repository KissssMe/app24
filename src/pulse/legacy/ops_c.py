# Stage C operations (legacy implementation)

_OFFSET_C = 10.0


def _compute_stage_c(x: float) -> float:
    """Compute stage C transformation."""
    return x + _OFFSET_C


def _get_offset_c() -> float:
    """Get offset C value."""
    return _OFFSET_C

