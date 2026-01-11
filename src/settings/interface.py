from src.settings.manager import _get_cached, _load_backup

def _fetch_standard():
    return _get_cached()

def _fetch_fallback():
    return _load_backup()

def get_current_coefficients():
    return _fetch_standard()
