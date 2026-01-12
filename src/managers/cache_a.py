from src.registries.loader_a import _build_a

_CACHE_A = None

def _get_a():
    global _CACHE_A
    if _CACHE_A is None:
        _CACHE_A = _build_a()
    return _CACHE_A
