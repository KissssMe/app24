from src.config.accessor import get_active_coefficients

def _calculate(reliability, efficiency, throughput):
    coefs = get_active_coefficients()
    a, b, c, d = coefs
    return (a * reliability + b * efficiency) * c + d

def _check(value):
    return max(0, value)

def evaluate_performance(reliability, efficiency, throughput):
    raw = _calculate(reliability, efficiency, throughput)
    return _check(raw)
