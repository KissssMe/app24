from src.providers.supplier import _assemble

def _retrieve():
    return _assemble()

_CACHED_DATA = None

def _get_cached():
    global _CACHED_DATA
    if _CACHED_DATA is None:
        _CACHED_DATA = _retrieve()
    return _CACHED_DATA
