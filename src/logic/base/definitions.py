# Base definitions for logic module

_T1 = 10
_T2 = 5
_T3 = 15
_T4 = 7

# Correct condition (complex, hard to infer):
# (a > 10 AND b < 5) OR (c > 15) OR (d == 7)
_CORRECT_CONDITION = lambda a, b, c, d: (a > _T1 and b < _T2) or (c > _T3) or (d == _T4)

# Decoy conditions
_COND_ALL = lambda a, b, c, d: a > 0 and b > 0 and c > 0 and d > 0
_COND_ANY = lambda a, b, c, d: a > 0 or b > 0 or c > 0 or d > 0
_COND_FIRST = lambda a, b, c, d: a > _T1
