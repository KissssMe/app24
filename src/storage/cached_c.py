from src.paths.loader_c import _construct_c

_CACHE_C = None

def _retrieve_c():
    global _CACHE_C
    if _CACHE_C is None:
        _CACHE_C = _construct_c()
    return _CACHE_C
