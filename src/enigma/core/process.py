# Core offset processing
from .transform import _apply_transform


def _fetch_offset() -> int:
    """Fetch the offset value through transform chain."""
    raw = _apply_transform()
    return raw


def _process_raw(value: int) -> int:
    """Process raw value."""
    return value


def _validate_offset(offset: int) -> bool:
    """Validate offset is in valid range."""
    return 0 <= offset < 26



