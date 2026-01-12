# Stage A core implementation
from .data_a import _PARAM_FACTOR_A, _PARAM_OFFSET_A


def _get_stage_a_params():
    """Get stage A parameters."""
    return _PARAM_FACTOR_A, _PARAM_OFFSET_A


def _compute_with_params_a(x: float) -> float:
    """Compute using stage A parameters."""
    factor, offset = _get_stage_a_params()
    return x * factor + offset

