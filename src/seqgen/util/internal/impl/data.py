# Sequence data storage

# This sequence follows a non-standard rule:
# Base: n^2 + 2*n + 3
# Special: for n >= 5, add (n-4)^2 * 3

_SEQ_VALUES = {
    0: 3,
    1: 6,
    2: 11,
    3: 18,
    4: 27,
    5: 41,    # 38 + 3*1 = 41
    6: 63,    # 51 + 3*4 = 63
    7: 93,    # 66 + 3*9 = 93
    8: 131,   # 83 + 3*16 = 131
    9: 177,   # 102 + 3*25 = 177
}


def get_seq_data():
    """Get sequence data mapping."""
    return _SEQ_VALUES.copy()
