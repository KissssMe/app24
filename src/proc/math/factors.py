# Mathematical factors
_PRIMARY_MULT = 4
_SECONDARY_MULT = 2
_TERTIARY_MULT = 5

# Lookup tables
_FACTOR_TABLE = {
    0: 1,
    1: 2,
    2: 4,
    3: 8,
    4: 16,
}

def _get_table_value(idx):
    return _FACTOR_TABLE.get(idx % 5, 1)

