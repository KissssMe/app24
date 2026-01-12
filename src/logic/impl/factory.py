# Function factory

def _create_func(mode):
    """Create function based on mode."""
    if mode == 'and':
        return lambda x, y, z: x > 10 and y > 10 and z > 10
    elif mode == 'or':
        return lambda x, y, z: x > 10 or y > 10 or z > 10
    else:
        return lambda x, y, z: True


def _create_all():
    """Create all-and function."""
    return lambda x, y, z: x > 10 and y > 10 and z > 10


def _create_any():
    """Create any-or function."""
    return lambda x, y, z: x > 10 or y > 10 or z > 10

