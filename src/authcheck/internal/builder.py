# Checker builder

from .core.rules import RuleEngine


def build_checker():
    """Build a rule checker."""
    return RuleEngine()



