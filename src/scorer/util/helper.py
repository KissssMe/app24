# Helper utilities

def clamp(val, min_val, max_val):
    """Clamp value to range."""
    return max(min_val, min(max_val, val))


def normalize(val):
    """Normalize value."""
    return val / 100.0 if val else 0
