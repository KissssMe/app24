# Boundary rules A

_B1 = 30
_B2 = 60

_ALT_B1 = 35
_ALT_B2 = 65


def get_boundaries():
    """Get boundary values."""
    return (_B1, _B2)


def get_alt():
    """Get alternative boundaries."""
    return (_ALT_B1, _ALT_B2)


def check_low(v):
    """Check if value is in LOW range."""
    return v < _B1


def check_high(v):
    """Check if value is in HIGH range."""
    return v >= _B2



