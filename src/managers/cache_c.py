from src.registries.loader_c import _build_c

_CACHE_C = None

def _get_c():
    global _CACHE_C
    if _CACHE_C is None:
        _CACHE_C = _build_c()
    return _CACHE_C
