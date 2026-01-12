# Condition processor
from .cond.rules_a import get_check_func


def _get_checker():
    """Get the condition checker function."""
    return get_check_func()


def validate(a, b, c, d):
    """
    Validate inputs based on condition rules.
    
    Args:
        a, b, c, d: Integer values to validate
        
    Returns:
        True if validation passes, False otherwise
    """
    checker = _get_checker()
    return checker(a, b, c, d)


def check_condition(a, b, c, d):
    """
    Check if condition is met.
    
    Returns:
        "VALID" if condition met, "INVALID" otherwise
    """
    if validate(a, b, c, d):
        return "VALID"
    return "INVALID"
