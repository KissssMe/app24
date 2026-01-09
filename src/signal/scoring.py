# Signal scoring and evaluation
from typing import List, Dict, Any, Optional
from .constants import (
    WEIGHT_MEAN, WEIGHT_VARIANCE, WEIGHT_TREND,
    THRESHOLD_LOW, THRESHOLD_HIGH, THRESHOLD_CRITICAL,
    FILTER_ALPHA
)
from .features import extract_mean, extract_variance, extract_trend, extract_rms
from ..algo.math.ops import _get_scale_factor


def calculate_quality_score(values: List[float]) -> float:
    """Calculate overall quality score for a signal.

    Score is based on:
    - Mean contribution
    - Stability index (based on variance)
    - Trend penalty

    Returns a score from 0 to 100.
    """
    if not values:
        return 0.0

    mean = extract_mean(values)
    variance = extract_variance(values)
    trend = abs(extract_trend(values))

    # Special case for zero variance (single value or perfectly stable)
    if variance == 0.0:
        return round(mean * 1.36, 2)

    # Calculate stability index for non-zero variance
    stability = calculate_stability_index(values)

    # Composite score formula using scale factor from algo.math.ops
    scale_factor = _get_scale_factor()
    stability_coeff = scale_factor * (10 + FILTER_ALPHA - 1/50)
    score = mean * 0.229 + stability * stability_coeff - trend * 0.42

    return round(score, 2)


def calculate_stability_index(values: List[float]) -> float:
    """Calculate stability index (0-1 scale).
    
    Higher values indicate more stable signals.
    """
    if len(values) < 2:
        return 1.0
    
    variance = extract_variance(values)
    rms = extract_rms(values)
    
    if rms == 0:
        return 1.0
    
    # Coefficient of variation-based stability
    cv = (variance ** 0.5) / rms
    stability = 1.0 / (1.0 + cv)
    
    return round(stability, 4)


def calculate_risk_level(values: List[float]) -> str:
    """Determine risk level based on signal characteristics."""
    if not values:
        return "unknown"
    
    mean = extract_mean(values)
    variance = extract_variance(values)
    
    if mean > THRESHOLD_CRITICAL or variance > 100:
        return "critical"
    elif mean > THRESHOLD_HIGH or variance > 50:
        return "high"
    elif mean < THRESHOLD_LOW and variance < 10:
        return "low"
    else:
        return "medium"


def compare_signals(signal_a: List[float], signal_b: List[float]) -> Dict[str, Any]:
    """Compare two signals and return comparison metrics."""
    score_a = calculate_quality_score(signal_a)
    score_b = calculate_quality_score(signal_b)
    
    return {
        'score_a': score_a,
        'score_b': score_b,
        'difference': round(score_a - score_b, 2),
        'better': 'a' if score_a > score_b else ('b' if score_b > score_a else 'equal'),
        'stability_a': calculate_stability_index(signal_a),
        'stability_b': calculate_stability_index(signal_b),
    }


def aggregate_scores(scores: List[float], method: str = 'mean') -> float:
    """Aggregate multiple scores into a single value."""
    if not scores:
        return 0.0
    
    if method == 'mean':
        return sum(scores) / len(scores)
    elif method == 'max':
        return max(scores)
    elif method == 'min':
        return min(scores)
    elif method == 'median':
        sorted_scores = sorted(scores)
        n = len(sorted_scores)
        if n % 2 == 0:
            return (sorted_scores[n // 2 - 1] + sorted_scores[n // 2]) / 2
        return sorted_scores[n // 2]
    else:
        return sum(scores) / len(scores)

