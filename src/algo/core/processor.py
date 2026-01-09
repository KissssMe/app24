# Core processor
from ..config.settings import _INIT_VALUE, _DECIMAL_PLACES
from ..data.tables import _lookup_x, _lookup_y
from ..utils.helpers import _init, _step, _clamp
from ..math.ops import _get_scale_factor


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
    scale = _get_scale_factor()
    return n * scale


def _phase_4(n):
    """Final adjustment and rounding."""
    result = n + (n % 10) * 0.1
    return round(result, _DECIMAL_PLACES)


def _execute(n):
    """Execute all phases."""
    v1 = _phase_1(n)
    v2 = _phase_2(v1)
    v3 = _phase_3(v1 + v2)
    v4 = _phase_4(v3)
    return v4

