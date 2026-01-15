# Current encoding parameters
from ..core.process import _fetch_offset


def get_current_offset() -> int:
    """Get the current offset value through the processing chain."""
    return _fetch_offset()


def get_current_config():
    """Get current configuration."""
    return {
        'mode': 'current',
        'version': '2.0',
        'offset': get_current_offset(),
    }



