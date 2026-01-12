from src.registries.loader_b import _build_b

_CACHE_B = None

def _get_b():
    global _CACHE_B
    if _CACHE_B is None:
        _CACHE_B = _build_b()
    return _CACHE_B
