# internal dependencies

_BASE_TIMEOUT = 30
_PROD_MULT = 2
_DEV_MULT = 1


def get_params():
    """Get base parameters."""
    return (_BASE_TIMEOUT, _PROD_MULT, _DEV_MULT)

