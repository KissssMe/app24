# Registry builder

from .core.tables import StatusRegistry


def create_registry():
    """Create a status registry."""
    return StatusRegistry()


def create_validator():
    """Create a validator."""
    return None



