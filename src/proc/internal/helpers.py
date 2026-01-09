# Internal helper functions
from ..config.params import _OFFSET
from ..math.factors import _get_table_value


def _h1(x):
    return x + _OFFSET


def _h2(x):
    return x * 2


def _h3(x, y):
    return x + y


def _h4(x):
    t = _get_table_value(x)
    return t * x


def _h5(x):
    if x < 10:
        return x + 5
    elif x < 100:
        return x + 10
    else:
        return x + 20

