# Parser execution runner

from .compiler import compile_pattern


def run_parser(line):
    """Run compiled parser against input line."""
    parser = compile_pattern()
    return parser.extract(line)


def _get_runner_info():
    """Return runner metadata."""
    return {"version": "1.0", "mode": "regex"}


class _RunnerState:
    """Internal runner state."""
    
    def __init__(self):
        self._cache = {}
    
    def clear(self):
        self._cache = {}



