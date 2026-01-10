# Mode configurations for spark module
from .basic import get_basic_config, get_basic_scale, get_basic_offset
from .advanced import get_advanced_config, get_advanced_scale, get_advanced_offset

__all__ = [
    'get_basic_config', 'get_basic_scale', 'get_basic_offset',
    'get_advanced_config', 'get_advanced_scale', 'get_advanced_offset'
]

