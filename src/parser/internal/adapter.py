# Pattern adapter

from .core.regex import build_regex_parser


def create_adapter():
    """Create pattern adapter."""
    return build_regex_parser()


def _wrap_parser(parser):
    """Wrap parser for adapter."""
    return parser


class _AdapterConfig:
    """Adapter configuration."""
    
    def __init__(self):
        self._mode = "default"
    
    def set_mode(self, mode):
        self._mode = mode
    
    def get_mode(self):
        return self._mode



