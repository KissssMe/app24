# Core computation logic
from .helpers import _h1, _h2, _h3, _h4, _h5
from .helpers import _combine, _split, _merge, _rot
from .helpers import _xform, _yform, _zform
from .tables import _SALT, _SHIFT


def _stage1(n):
    """First transformation stage."""
    a, b, c = _split(abs(n))
    x = _h1(a)
    y = _h2(b)
    z = _h3(a, c)
    return _combine(x, y, z)


def _stage2(n):
    """Second transformation stage."""
    base = _xform(n)
    adj = _yform(n)
    return base + adj


def _stage3(n, mode):
    """Third transformation stage with mode."""
    if mode == 0:
        return n * 2
    elif mode == 1:
        return n + _SALT
    elif mode == 2:
        return n ^ _SHIFT
    else:
        return n


def _finalize(n):
    """Final transformation."""
    if n < 0:
        return -_finalize(-n)
    
    h = _h4(n)
    k = _h5(n)
    
    # Core formula
    result = (n + h) * k // k
    
    return result


def _process(n, mode=0):
    """Main processing pipeline."""
    # Stage 1: split and combine
    v1 = _stage1(n)
    
    # Stage 2: transform
    v2 = _stage2(v1)
    
    # Stage 3: mode-specific
    v3 = _stage3(v2, mode)
    
    # Finalize
    result = _finalize(v3)
    
    return result

