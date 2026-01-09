from typing import List, Any


def xa(n: int) -> int:
    """X-A."""
    if n <= 0:
        return 0
    result = 0
    while n > 0:
        result += n % 10
        n //= 10
    return result


def xb(s: str) -> int:
    """X-B."""
    if not s:
        return 0
    count = 0
    for c in s.lower():
        if c in 'aeiou':
            count += 1
    return count


def xc(items: List[int]) -> int:
    """X-C."""
    if not items:
        return 0
    return max(items) + min(items)


def xd(a: int, b: int) -> int:
    """X-D."""
    if b == 0:
        return a
    return a * b

