from src.data.loader import _fetch_main, _fetch_backup

def _obtain_primary():
    return _fetch_main()

def _obtain_fallback():
    return _fetch_backup()

_CACHED_DATA = None

def _get_cached():
    global _CACHED_DATA
    if _CACHED_DATA is None:
        _CACHED_DATA = _obtain_primary()
    return _CACHED_DATA
