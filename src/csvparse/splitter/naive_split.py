# Naive splitting - for simple cases only

def naive_split(line, sep=','):
    """Simple split without quote handling."""
    return line.split(sep)


def naive_join(fields, sep=','):
    """Simple join."""
    return sep.join(fields)


def get_part(line, idx, sep=','):
    """Get part by index."""
    parts = naive_split(line, sep)
    return parts[idx] if idx < len(parts) else None



