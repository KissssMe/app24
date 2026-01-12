# Condition processor - 3 layer boolean evaluation
from .cond.rules_a import eval_cond_a, eval_cond_b, eval_cond_c, eval_cond_d
from .core.combiner_a import combine_part1, combine_part2, combine_final


def _evaluate_conditions(a, b, c, d):
    """Evaluate individual conditions."""
    c1 = eval_cond_a(a)
    c2 = eval_cond_b(b)
    c3 = eval_cond_c(c)
    c4 = eval_cond_d(d)
    return c1, c2, c3, c4


def _combine_results(c1, c2, c3, c4):
    """Combine condition results."""
    part1 = combine_part1(c1, c2)
    part2 = combine_part2(c3, c4)
    return combine_final(part1, part2)


def validate(a, b, c, d):
    """
    Validate inputs based on condition rules.
    
    Correct logic should be:
    (a > 10 OR b < 5) AND (c > 15 OR d >= 0)
    
    Args:
        a, b, c, d: Integer values to validate
        
    Returns:
        True if validation passes, False otherwise
    """
    c1, c2, c3, c4 = _evaluate_conditions(a, b, c, d)
    return _combine_results(c1, c2, c3, c4)


def check_condition(a, b, c, d):
    """
    Check if condition is met.
    
    Returns:
        "VALID" if condition met, "INVALID" otherwise
    """
    if validate(a, b, c, d):
        return "VALID"
    return "INVALID"
