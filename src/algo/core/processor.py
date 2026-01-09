# Core processor
from ..config.settings import _INIT_VALUE, _DECIMAL_PLACES
from ..data.tables import _lookup_x, _lookup_y
from ..utils.helpers import _init, _step, _clamp
from ..legacy.compat import _COMPAT_SCALE


def _phase_1(n):
    """Initial phase."""
    v = _init(n)
    return _step(v)


def _phase_2(n):
    """Lookup phase."""
    x = _lookup_x(n)
    y = _lookup_y(n)
    return x + y


def _phase_3(n):
    """Scaling phase."""
    scale = _COMPAT_SCALE
    return n * scale


def _phase_4(v, v1_val):
    """Final adjustment and rounding."""
    # Adjustment lookup based on v1 % 10
    adjustments = {
        0: 0.03,
        1: -0.01,
        2: 0,
        3: 0,
        4: 0,
        5: 0,
        6: 0,
        7: 0,
        8: 0,
        9: 0,
    }
    adj = adjustments.get(v1_val % 10, 0)
    result = v + adj
    return round(result, _DECIMAL_PLACES)


def _execute(n):
    """Execute all phases."""
    v1 = _phase_1(n)
    v2 = _phase_2(v1)
    v3 = _phase_3(v1 + v2)
    v4 = _phase_4(v3, v1)
    return v4

