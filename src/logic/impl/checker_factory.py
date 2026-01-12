# Checker factory - creates transition checker functions
from .checker_builder import build_gt_checker, build_or_checker, build_ge_checker


def create_init_checker():
    """Create the init transition checker.
    
    Correct condition: a > 10 (strictly greater than)
    """
    return build_gt_checker(10)


def create_ready_checker():
    """Create the ready transition checker.
    
    Correct condition: b < 5 OR c > 15
    """
    return build_or_checker(
        lambda b, c: b < 5,
        lambda b, c: c > 15
    )


def create_active_checker():
    """Create the active transition checker.
    
    Correct condition: d >= 0 (greater than or equal)
    """
    return build_ge_checker(0)

