# Core logic implementation

from ...rules.schema import _THRESHOLD_A, _THRESHOLD_B, _THRESHOLD_C, _THRESHOLD_D


class ConditionEvaluator:
    """Evaluator for order conditions."""
    
    def __init__(self, ta, tb, tc, td):
        self._ta = ta
        self._tb = tb
        self._tc = tc
        self._td = td
    
    def check(self, a, b, c, d):
        """Check all conditions."""
        p1 = self._eval_part1(a, b)
        p2 = self._eval_part2(c, d)
        return p1 and p2
    
    def _eval_part1(self, a, b):
        """Evaluate first part: (a > ta) OR (b < tb)."""
        return (a > self._ta) or (b < self._tb)
    
    def _eval_part2(self, c, d):
        """Evaluate second part: (c > tc) OR (d >= td)."""
        return (c > self._tc) or (d >= self._td)


def build_evaluator():
    """Build condition evaluator with schema values."""
    return ConditionEvaluator(
        _THRESHOLD_A,
        _THRESHOLD_B,
        _THRESHOLD_C,
        _THRESHOLD_D
    )


def _create_default_evaluator():
    """Create evaluator with default values."""
    return ConditionEvaluator(10, 5, 15, 0)

