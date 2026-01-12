# Function factory - creates condition and combiner functions
from ..base.definitions import _OP_GT, _OP_LT, _OP_GE, _OP_LE


def _create_cond_func(op_type, threshold):
    """Create condition function based on operator type."""
    if op_type == 'gt':
        return lambda x: x > threshold
    elif op_type == 'lt':
        return lambda x: x < threshold
    elif op_type == 'ge':
        return lambda x: x >= threshold
    elif op_type == 'le':
        return lambda x: x <= threshold
    else:
        return lambda x: True


def _create_combiner(mode):
    """Create combiner function based on mode."""
    if mode == 'and':
        return lambda x, y: x and y
    elif mode == 'or':
        return lambda x, y: x or y
    else:
        return lambda x, y: x


def _create_all():
    """Create all-and combiner."""
    return lambda x, y: x and y


def _create_any():
    """Create any-or combiner."""
    return lambda x, y: x or y
