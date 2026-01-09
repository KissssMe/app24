# Lookup tables and constants
_T1 = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377]
_T2 = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096]
_T3 = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]

_M1 = {
    'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5,
    'f': 6, 'g': 7, 'h': 8, 'i': 9, 'j': 10,
}

_M2 = {i: i * i for i in range(100)}
_M3 = {i: i * 2 + 1 for i in range(100)}

_SHIFT = 7
_MASK = 0xFF
_SALT = 42

def _lookup_t1(idx):
    if 0 <= idx < len(_T1):
        return _T1[idx]
    return idx

def _lookup_t2(idx):
    if 0 <= idx < len(_T2):
        return _T2[idx]
    return 1

def _lookup_t3(idx):
    if 0 <= idx < len(_T3):
        return _T3[idx]
    return idx + 1

def _get_square(n):
    return _M2.get(n, n * n)

def _get_odd(n):
    return _M3.get(n, n * 2 + 1)

