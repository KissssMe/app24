# Rule evaluator

from ..internal.builder import build_checker


def create_evaluator():
    """Create a rule evaluator."""
    return build_checker()



