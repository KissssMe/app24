from src.utils.alpha_helpers import _build_alpha

def _load_alpha():
    return _build_alpha()

_CACHED_ALPHA = None

def _get_cached_alpha():
    global _CACHED_ALPHA
    if _CACHED_ALPHA is None:
        _CACHED_ALPHA = _load_alpha()
    return _CACHED_ALPHA
