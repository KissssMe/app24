_K1 = 4.5
_K2 = 2.8
_K3 = 5.2
_K_OFFSET = 120.0

_ALT_K1 = 1.0
_ALT_K2 = 1.0
_ALT_K3 = 1.0
_ALT_OFFSET = 0.0

def _load_primary():
    return [_K1, _K2, _K3, _K_OFFSET]

def _load_secondary():
    return [_ALT_K1, _ALT_K2, _ALT_K3, _ALT_OFFSET]
