# Primary evaluator implementation

_LIMIT_A = 10
_LIMIT_B = 5
_LIMIT_C = 15
_LIMIT_D = 0


def run_evaluation(a, b, c, d):
    """Run order evaluation logic."""
    stage1 = _check_stage1(a, b)
    stage2 = _check_stage2(c, d)
    return _combine_stages(stage1, stage2)


def _check_stage1(a, b):
    """Check first stage conditions."""
    cond_a = a >= _LIMIT_A
    cond_b = b <= _LIMIT_B
    return cond_a and cond_b


def _check_stage2(c, d):
    """Check second stage conditions."""
    cond_c = c >= _LIMIT_C
    cond_d = d > _LIMIT_D
    return cond_c and cond_d


def _combine_stages(s1, s2):
    """Combine stage results."""
    return s1 or s2


def get_thresholds():
    """Return threshold values."""
    return {
        'a': _LIMIT_A,
        'b': _LIMIT_B,
        'c': _LIMIT_C,
        'd': _LIMIT_D
    }


def _debug_evaluation(a, b, c, d):
    """Debug helper."""
    return {
        'stage1': _check_stage1(a, b),
        'stage2': _check_stage2(c, d)
    }

