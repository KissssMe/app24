from src.utils.helpers import _build_x, _build_y

def _load_x():
    return _build_x()

def _load_y():
    return _build_y()

_CACHED = None

def _get_cached():
    global _CACHED
    if _CACHED is None:
        _CACHED = _load_x()
    return _CACHED
