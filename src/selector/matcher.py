# Match processor
from .rules.rules_a import get_match_func


def _get_matcher():
    """Get matcher function."""
    return get_match_func()


def match(a, b, c, d):
    """
    Check if values match criteria.
    
    Args:
        a: First value
        b: Second value
        c: Third value
        d: Fourth value
    
    Returns:
        bool: True if matches, False otherwise
    """
    fn = _get_matcher()
    return fn(a, b, c, d)


def check_match(values):
    """
    Check match for a tuple of values.
    
    Args:
        values: Tuple of (a, b, c, d)
    
    Returns:
        bool: True if matches, False otherwise
    """
    if len(values) != 4:
        return False
    return match(*values)



