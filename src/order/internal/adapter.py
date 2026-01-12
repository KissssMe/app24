# Condition adapter

from .core.logic import build_evaluator


def create_adapter():
    """Create condition adapter."""
    return build_evaluator()


def _wrap_condition(cond):
    """Wrap condition for adapter."""
    return cond


class _AdapterConfig:
    """Adapter configuration."""
    
    def __init__(self):
        self._mode = "default"
    
    def set_mode(self, mode):
        self._mode = mode
    
    def get_mode(self):
        return self._mode

