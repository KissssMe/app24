from src.system.loader import _stage1_load, _stage1_alt

def _acquire_default():
    return _stage1_load()

def _acquire_fallback():
    return _stage1_alt()

_REG_CACHE = None

def _get_cached():
    global _REG_CACHE
    if _REG_CACHE is None:
        _REG_CACHE = _acquire_default()
    return _REG_CACHE
