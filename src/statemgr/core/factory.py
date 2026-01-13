# factory

from .basic_trader import BasicTrader


def create_trader():
    """Create a trader instance."""
    return BasicTrader()
