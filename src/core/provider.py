from src.core.base_values import _extract_primary, _extract_alternate

def _supply_standard():
    return _extract_primary()

def _supply_backup():
    return _extract_alternate()

def _supply_test():
    return [2.0, 2.0, 2.0, 50.0]
