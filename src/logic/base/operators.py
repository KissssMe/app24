# Base operators for logic operations


def op_gt(x, threshold):
    """Greater than operator."""
    return x > threshold


def op_ge(x, threshold):
    """Greater than or equal operator."""
    return x >= threshold


def op_lt(x, threshold):
    """Less than operator."""
    return x < threshold


def op_le(x, threshold):
    """Less than or equal operator."""
    return x <= threshold


def op_and(a, b):
    """Logical AND operator."""
    return a and b


def op_or(a, b):
    """Logical OR operator."""
    return a or b


def op_not(a):
    """Logical NOT operator."""
    return not a

