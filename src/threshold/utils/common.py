# Common utilities

_CACHE = {}


def _c1(key, value=None):
    """Cache get/set."""
    if value is not None:
        _CACHE[key] = value
    return _CACHE.get(key)


def _c2(key):
    """Cache clear."""
    if key in _CACHE:
        del _CACHE[key]


def _format(v):
    """Format value."""
    return f"{v:03d}"


def _parse(s):
    """Parse string."""
    try:
        return int(s)
    except:
        return 0


def _merge(a, b):
    """Merge dicts."""
    result = dict(a)
    result.update(b)
    return result



