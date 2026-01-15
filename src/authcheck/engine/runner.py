# Rule engine runner

from .evaluator import create_evaluator


def run_check(level, role, flags):
    """Run access check using rule engine."""
    evaluator = create_evaluator()
    return evaluator.check(level, role, flags)


def get_engine_result(level, role, flags):
    """Get result as string."""
    if run_check(level, role, flags):
        return "GRANTED"
    return "DENIED"



