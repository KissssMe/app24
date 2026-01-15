# Registry loader

from ..internal.builder import create_registry


def load_registry():
    """Load the status registry."""
    return create_registry()


def get_default():
    """Get default registry."""
    return load_registry()



