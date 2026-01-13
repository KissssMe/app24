# Auxiliary functions

_CACHE = {}


def cache_get(key):
    """Get cached value."""
    return _CACHE.get(key)


def cache_set(key, val):
    """Set cached value."""
    _CACHE[key] = val


def cache_clear():
    """Clear cache."""
    _CACHE.clear()
