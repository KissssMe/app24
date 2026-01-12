# Fetch stage A configuration
from ..core.impl_a import _get_stage_a_params


def _fetch_stage_a_config():
    """Fetch stage A configuration."""
    return _get_stage_a_params()


def _validate_stage_a_config() -> bool:
    """Validate stage A configuration."""
    factor, offset = _fetch_stage_a_config()
    return factor > 0 and offset >= 0

