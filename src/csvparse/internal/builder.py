# Handler builder

from .core.fsm import FieldProcessor


def create_handler():
    """Create a processing handler."""
    return FieldProcessor()


def create_validator():
    """Create a validation handler."""
    return None  # Not implemented



