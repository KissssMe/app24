from src.deprecated.old_quality_config import fetch_deprecated_weights

def _compute(completeness, accuracy, consistency):
    weights = fetch_deprecated_weights()
    return weights[0] * completeness + weights[1] * accuracy + weights[2] * consistency + weights[3]

def _adjust(score):
    return score * 1.0

def _clamp(score):
    return max(0, score)

def evaluate_quality(completeness, accuracy, consistency):
    raw = _compute(completeness, accuracy, consistency)
    adjusted = _adjust(raw)
    return _clamp(adjusted)
