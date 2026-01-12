from src.shield.core import process


def run(agent, record, op):
    """Facade entry."""
    return process(agent, record, op)
