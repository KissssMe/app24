# Factor providers
from .legacy import get_factor_v1
from .current import get_factor_v2

__all__ = ['get_factor_v1', 'get_factor_v2']

