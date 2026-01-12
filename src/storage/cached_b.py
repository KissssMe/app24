from src.paths.loader_b import _construct_b

_CACHE_B = None

def _retrieve_b():
    global _CACHE_B
    if _CACHE_B is None:
        _CACHE_B = _construct_b()
    return _CACHE_B
