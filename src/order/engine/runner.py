# Rule execution runner

from .compiler import compile_ruleset


def execute_rules(a, b, c, d):
    """Execute compiled rules against input."""
    compiled = compile_ruleset()
    return compiled.evaluate(a, b, c, d)


def _get_runner_info():
    """Return runner metadata."""
    return {"version": "1.0", "mode": "standard"}


class _RunnerState:
    """Internal runner state."""
    
    def __init__(self):
        self._cache = {}
    
    def clear(self):
        self._cache = {}

