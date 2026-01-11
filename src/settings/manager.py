from src.settings.assembler import _build_primary, _build_alternative

def _load_main():
    return _build_primary()

def _load_backup():
    return _build_alternative()

_CACHE = None

def _get_cached():
    global _CACHE
    if _CACHE is None:
        _CACHE = _load_main()
    return _CACHE
