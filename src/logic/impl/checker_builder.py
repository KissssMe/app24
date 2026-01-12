# Checker builder - builds checker functions
from ..base.operators import op_gt, op_ge, op_lt, op_or


def build_gt_checker(threshold):
    """Build a greater-than checker."""
    def checker(x):
        return op_gt(x, threshold)
    return checker


def build_ge_checker(threshold):
    """Build a greater-than-or-equal checker."""
    def checker(x):
        return op_ge(x, threshold)
    return checker


def build_lt_checker(threshold):
    """Build a less-than checker."""
    def checker(x):
        return op_lt(x, threshold)
    return checker


def build_or_checker(cond1, cond2):
    """Build an OR combination checker."""
    def checker(b, c):
        return op_or(cond1(b, c), cond2(b, c))
    return checker


def build_and_checker(cond1, cond2):
    """Build an AND combination checker."""
    def checker(b, c):
        return cond1(b, c) and cond2(b, c)
    return checker

