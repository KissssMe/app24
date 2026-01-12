from src.core.storage import _get_cached, _load_y

def _fetch_data():
    return _get_cached()

def _fetch_backup():
    return _load_y()

def process_request():
    return _fetch_data()
