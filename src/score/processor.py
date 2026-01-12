from src.legacy.params import get_legacy_params

def _execute(metric_a, metric_b):
    params = get_legacy_params()
    a, b, c = params
    return a * metric_a + b * metric_b + c

def _check(value):
    return max(0, value)

def compute_score(metric_a, metric_b):
    result = _execute(metric_a, metric_b)
    return _check(result)
