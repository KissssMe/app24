# Matcher factory - distractor
_CACHE = {}


def _create_matcher(config):
    """Create matcher from config."""
    if config in _CACHE:
        return _CACHE[config]
    
    def _m(a, b, c, d):
        return a > 5 and b > 5
    
    _CACHE[config] = _m
    return _m


def _get_cached():
    """Get cached matchers."""
    return list(_CACHE.keys())



