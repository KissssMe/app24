# Stage C core implementation
from .data_c import _PARAM_OFFSET_C


def _get_stage_c_params():
    """Get stage C parameters."""
    return _PARAM_OFFSET_C


def _compute_with_params_c(x: float) -> float:
    """Compute using stage C parameters."""
    offset = _get_stage_c_params()
    return x + offset

