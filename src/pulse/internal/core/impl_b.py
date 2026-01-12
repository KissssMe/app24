# Stage B core implementation
from .data_b import _PARAM_FACTOR_B


def _get_stage_b_params():
    """Get stage B parameters."""
    return _PARAM_FACTOR_B


def _compute_with_params_b(x: float) -> float:
    """Compute using stage B parameters."""
    factor = _get_stage_b_params()
    return x * factor

