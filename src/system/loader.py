from src.system.base_config import _fetch_primary, _fetch_temp

def _stage1_load():
    return _fetch_primary()

def _stage1_alt():
    return _fetch_temp()

def _stage1_backup():
    return [2.0, 2.0, 2.0, 50.0]
