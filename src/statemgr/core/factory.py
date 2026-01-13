# factory

from .basic_proc import BasicProcessor


def create_processor():
    """Create a processor instance."""
    return BasicProcessor()
