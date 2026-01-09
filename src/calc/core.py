# Core calculation logic
from .constants import PRECISION, MODE_A, MODE_B, MODE_C
from .utils import _apply_offset, _apply_scale, _mod_base, _digit_sum
from .transforms import _tx, _ty, _tz, _combine_xy, _combine_xyz, _chain_transform


def _step1(n):
    """First calculation step."""
    base = _apply_offset(n)
    scaled = _apply_scale(base)
    return scaled


def _step2(n, mode):
    """Second calculation step with mode."""
    if mode == MODE_A:
        # Mode A: apply tx then offset
        t = _tx(n)
        return _apply_offset(t)
    elif mode == MODE_B:
        # Mode B: apply ty then scale
        t = _ty(n)
        return _apply_scale(t)
    elif mode == MODE_C:
        # Mode C: chain transform
        return _chain_transform(n)
    else:
        return n


def _step3(n):
    """Third calculation step: adjustment."""
    # Adjust based on digit sum
    ds = _digit_sum(n)
    
    # Core adjustment formula
    if ds > 15:
        adj = ds * 2
    else:
        adj = ds + 5
    
    return n + adj


def _finalize(n):
    """Final step: normalize result."""
    # Ensure positive
    result = abs(n)
    
    # Apply modular reduction for large values
    if result > 10000:
        result = result % 10000 + result // 10000
    
    return result


def _compute(n, mode=MODE_A):
    """Main computation pipeline."""
    # Step 1: initial processing
    v1 = _step1(n)
    
    # Step 2: mode-specific transform
    v2 = _step2(v1, mode)
    
    # Step 3: adjustment
    v3 = _step3(v2)
    
    # Final: normalize
    result = _finalize(v3)
    
    return result

