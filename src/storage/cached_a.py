from src.paths.loader_a import _construct_a

_CACHE_A = None

def _retrieve_a():
    global _CACHE_A
    if _CACHE_A is None:
        _CACHE_A = _construct_a()
    return _CACHE_A
