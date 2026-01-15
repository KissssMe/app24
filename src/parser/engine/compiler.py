# Pattern compiler

from ..rules.patterns import get_pattern_config


class CompiledParser:
    """Compiled parser for log extraction."""
    
    def __init__(self, config):
        self._config = config
    
    def extract(self, line):
        """Extract fields using compiled pattern."""
        return self._config.parse(line)


def compile_pattern():
    """Compile pattern into executable parser."""
    config = get_pattern_config()
    return CompiledParser(config)


def _validate_pattern(pattern):
    """Validate pattern structure."""
    return pattern is not None


def _optimize_pattern(pattern):
    """Optimize pattern for execution."""
    return pattern



