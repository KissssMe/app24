# Configuration settings

DEFAULT_MODE = "standard"
FALLBACK_MODE = "simple"

_INTERNAL_FLAG = True
_DEBUG_ENABLED = False


def get_mode():
    """Get current mode."""
    return DEFAULT_MODE


def is_debug():
    """Check if debug mode."""
    return _DEBUG_ENABLED
