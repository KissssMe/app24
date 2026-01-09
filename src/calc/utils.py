# Utility functions
from .constants import PRIMES, FIBS, POWERS, _OFFSET, _SCALE, _BASE


def _is_prime(n):
    if n < 2:
        return False
    if n in PRIMES:
        return True
    for p in PRIMES:
        if p * p > n:
            break
        if n % p == 0:
            return False
    return True


def _nearest_prime(n):
    if n <= 2:
        return 2
    for p in PRIMES:
        if p >= n:
            return p
    return PRIMES[-1]


def _fib_index(n):
    for i, f in enumerate(FIBS):
        if f >= n:
            return i
    return len(FIBS) - 1


def _get_fib(idx):
    if 0 <= idx < len(FIBS):
        return FIBS[idx]
    return FIBS[-1]


def _get_power(idx):
    if 0 <= idx < len(POWERS):
        return POWERS[idx]
    return POWERS[-1]


def _digit_sum(n):
    return sum(int(d) for d in str(abs(n)))


def _digit_product(n):
    result = 1
    for d in str(abs(n)):
        if d != '0':
            result *= int(d)
    return result


def _reverse_digits(n):
    s = str(abs(n))
    return int(s[::-1]) * (1 if n >= 0 else -1)


def _apply_offset(n):
    return n + _OFFSET


def _apply_scale(n):
    return n * _SCALE // 100


def _mod_base(n):
    return n % _BASE

