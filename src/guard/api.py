from src.guard.engine import evaluate


def verify(node, item, mode):
    """API entry."""
    return evaluate(node, item, mode)
