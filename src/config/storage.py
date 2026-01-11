from src.config.values import _assemble_primary, _assemble_alternative

def _fetch_main():
    return _assemble_primary()

def _fetch_backup():
    return _assemble_alternative()

_CACHE = None

def _retrieve_cached():
    global _CACHE
    if _CACHE is None:
        _CACHE = _fetch_main()
    return _CACHE
