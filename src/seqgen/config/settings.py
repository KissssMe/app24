# Configuration settings

MODE_DEFAULT = "standard"
MODE_FAST = "optimized"

_CACHE_SIZE = 100
_DEBUG = False


def get_mode():
    """Get current mode."""
    return MODE_DEFAULT
