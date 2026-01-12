# Fetch stage C configuration
from ..core.impl_c import _get_stage_c_params


def _fetch_stage_c_config():
    """Fetch stage C configuration."""
    return _get_stage_c_params()


def _validate_stage_c_config() -> bool:
    """Validate stage C configuration."""
    offset = _fetch_stage_c_config()
    return offset >= 0

