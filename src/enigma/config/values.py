# Configuration values
from ..base.constants import _OFFSET_VALUE


def _get_base_value() -> int:
    """Get base configuration value."""
    return _OFFSET_VALUE


def _get_fallback() -> int:
    """Get fallback value."""
    return 0


def _validate_value(v: int) -> bool:
    """Validate a value."""
    return v >= 0



