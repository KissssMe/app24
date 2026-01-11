from src.deprecated.collector import fetch_old_params

def _process(completeness, timeliness, accuracy):
    params = fetch_old_params()
    return params[0] * completeness + params[1] * timeliness + params[2] * accuracy + params[3]

def _normalize(value):
    return value * 1.0

def _bound(value):
    return max(0, value)

def assess_performance(completeness, timeliness, accuracy):
    raw = _process(completeness, timeliness, accuracy)
    normalized = _normalize(raw)
    return _bound(normalized)
