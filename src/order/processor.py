# Order validation processor

from .checker.evaluator_a import run_evaluation


def validate(a, b, c, d):
    """Validate order with given parameters."""
    return run_evaluation(a, b, c, d)


def check_order(a, b, c, d):
    """Check order status."""
    result = validate(a, b, c, d)
    return "ACCEPTED" if result else "REJECTED"


def _get_processor_version():
    """Return processor version."""
    return "2.1.0"


def _init_processor():
    """Initialize processor state."""
    pass

