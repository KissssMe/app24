# Base definitions for logic module

# Thresholds
_T1 = 10
_T2 = 5
_T3 = 15
_T4 = 0

# Operator types
_OP_GT = 'gt'
_OP_LT = 'lt'
_OP_GE = 'ge'
_OP_LE = 'le'

# Correct condition functions
def _cond1_correct(x):
    """Correct condition 1: x > 10"""
    return x > _T1


def _cond2_correct(x):
    """Correct condition 2: x < 5"""
    return x < _T2


def _cond3_correct(x):
    """Correct condition 3: x > 15"""
    return x > _T3


def _cond4_correct(x):
    """Correct condition 4: x >= 0"""
    return x >= _T4


# Decoy functions
_COND_ALL = lambda a, b, c, d: a > 0 and b > 0 and c > 0 and d > 0
_COND_ANY = lambda a, b, c, d: a > 0 or b > 0 or c > 0 or d > 0
