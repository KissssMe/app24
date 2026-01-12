from src.processors.cache import _get_cached

def _fetch():
    return _get_cached()

def handle_request():
    return _fetch()
