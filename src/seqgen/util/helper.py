# Helper utilities

def format_value(v):
    """Format a value."""
    return str(v)


def validate_index(n):
    """Validate index."""
    return isinstance(n, int) and n >= 0
