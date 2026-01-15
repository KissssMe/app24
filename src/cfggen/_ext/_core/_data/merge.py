# merge

from .net import get_net
from .ops import get_ops


def build(mode):
    """Build complete config by merging net and ops."""
    if mode is None:
        return {}
    net = get_net(mode)
    ops = get_ops(mode)
    return {**net, **ops}



