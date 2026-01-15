# Pattern definitions

from ..internal.adapter import create_adapter


def get_pattern_config():
    """Get pattern configuration."""
    adapter = create_adapter()
    return adapter


def _get_default_pattern():
    """Return default pattern string."""
    return r'\[(.+?)\] (\w+): (.+)'


class _PatternBuilder:
    """Builder for pattern configurations."""
    
    def __init__(self):
        self._parts = []
    
    def add_part(self, part):
        self._parts.append(part)
    
    def build(self):
        return ''.join(self._parts)



