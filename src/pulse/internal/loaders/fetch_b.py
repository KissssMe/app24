# Fetch stage B configuration
from ..core.impl_b import _get_stage_b_params


def _fetch_stage_b_config():
    """Fetch stage B configuration."""
    return _get_stage_b_params()


def _validate_stage_b_config() -> bool:
    """Validate stage B configuration."""
    factor = _fetch_stage_b_config()
    return factor > 0

