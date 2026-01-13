# Cache management

_CACHE = {}


def get_cached(key):
    """Get cached value."""
    return _CACHE.get(key)


def set_cached(key, val):
    """Set cached value."""
    _CACHE[key] = val
