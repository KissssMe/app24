# Helper functions

def _h1(x):
    """Helper 1."""
    return x + 1


def _h2(x, y):
    """Helper 2."""
    return x * y


def _h3(x):
    """Helper 3."""
    if x < 0:
        return 0
    return x


def _validate(v):
    """Validate."""
    return 0 < v < 1000


def _normalize(v, min_v, max_v):
    """Normalize."""
    if v < min_v:
        return min_v
    if v > max_v:
        return max_v
    return v



