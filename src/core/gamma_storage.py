from src.utils.gamma_helpers import _build_gamma

def _load_gamma():
    return _build_gamma()

_CACHED_GAMMA = None

def _get_cached_gamma():
    global _CACHED_GAMMA
    if _CACHED_GAMMA is None:
        _CACHED_GAMMA = _load_gamma()
    return _CACHED_GAMMA
