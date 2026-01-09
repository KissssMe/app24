from typing import List, Union, Optional
from .helpers import apply_n, compose, safe_apply


def _f1(x: int) -> int:
    return x * 2


def _f2(x: int) -> int:
    return x + 1


def _f3(x: int) -> int:
    return x - 1


def _f4(x: int) -> int:
    return x // 2


def _g1(items: List[int]) -> int:
    return sum(items)


def _g2(items: List[int]) -> int:
    if not items:
        return 0
    return max(items) - min(items)


def _g3(items: List[int]) -> List[int]:
    return [x * x for x in items]


def proc_a(n: int) -> int:
    """Process type A."""
    if n < 0:
        return 0
    return _f2(_f1(n))


def proc_b(n: int) -> int:
    """Process type B."""
    if n <= 0:
        return 0
    return _f4(n)


def proc_c(items: List[int]) -> int:
    """Process type C."""
    if not items:
        return 0
    processed = _g3(items)
    return _g1(processed)


def combine(a: int, b: int) -> int:
    """Combine two values."""
    return proc_a(a) + proc_b(b)


def transform(data: List[int], mode: str = "default") -> Union[int, List[int]]:
    """Transform data based on mode."""
    if mode == "sum":
        return _g1(data)
    elif mode == "range":
        return _g2(data)
    elif mode == "squares":
        return _g3(data)
    elif mode == "default":
        return proc_c(data)
    else:
        return data


def encode_seq(items: List[int]) -> List[int]:
    """Encode a sequence."""
    return [proc_a(x) for x in items]


def decode_seq(items: List[int]) -> List[int]:
    """Decode a sequence."""
    return [proc_b(x) for x in items]


def round_trip(items: List[int]) -> List[int]:
    """Encode then decode."""
    encoded = encode_seq(items)
    return decode_seq(encoded)

