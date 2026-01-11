from src.data.constants import _load_primary, _load_secondary

def _fetch_main():
    return _load_primary()

def _fetch_backup():
    return _load_secondary()

def _fetch_test():
    return [2.0, 2.0, 2.0, 100.0]
