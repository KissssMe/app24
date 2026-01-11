from src.core.provider import _supply_standard, _supply_backup

def _retrieve_main():
    return _supply_standard()

def _retrieve_secondary():
    return _supply_backup()

_CACHE = None

def _get_cached_values():
    global _CACHE
    if _CACHE is None:
        _CACHE = _retrieve_main()
    return _CACHE
