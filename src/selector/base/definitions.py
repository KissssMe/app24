# Base definitions - correct logic
_A_THRESHOLD = 15
_B_THRESHOLD = 8
_C_MOD_BASE = 7
_C_MOD_TARGET = 3
_D_EXACT = 42
_SUM_TARGET = 25


def _CORRECT_MATCHER(a, b, c, d):
    """
    Correct matching logic.
    
    Match conditions (OR):
    - Condition 1: a >= 15 AND b < 8
    - Condition 2: c % 7 == 3
    - Condition 3: d == 42
    - Condition 4: a + b == 25
    """
    cond1 = a >= _A_THRESHOLD and b < _B_THRESHOLD
    cond2 = c % _C_MOD_BASE == _C_MOD_TARGET
    cond3 = d == _D_EXACT
    cond4 = a + b == _SUM_TARGET
    return cond1 or cond2 or cond3 or cond4



