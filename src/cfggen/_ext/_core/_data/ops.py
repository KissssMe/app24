# ops config

_BASE_TIMEOUT = 30
_MULT = {"prod": 2, "dev": 1, "staging": 1}
_RETRY = {"prod": 3, "dev": 1, "staging": 2}


def get_ops(mode):
    """Get ops config."""
    m = mode if mode in _MULT else "staging"
    return {
        "timeout": _BASE_TIMEOUT * _MULT.get(m, 1),
        "retry": _RETRY.get(m, 2),
    }



