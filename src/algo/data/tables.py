# Data tables
_TABLE_X = [0, 1, 3, 6, 10, 15, 21, 28, 36, 45]
_TABLE_Y = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512]

# Mapping
_MAP_A = {i: i * 2 for i in range(20)}
_MAP_B = {i: i + 10 for i in range(20)}

def _lookup_x(idx):
    return _TABLE_X[idx % len(_TABLE_X)]

def _lookup_y(idx):
    return _TABLE_Y[idx % len(_TABLE_Y)]

