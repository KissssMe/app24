# Main signal processing pipeline
from typing import List, Dict, Any, Optional, Tuple
from dataclasses import dataclass, field

from .constants import (
    MODE_FAST, MODE_ACCURATE, MODE_BALANCED, DEFAULT_MODE,
    FILTER_ALPHA, WINDOW_SMALL, WINDOW_LARGE
)
from .filters import exponential_smooth, moving_average, differential_filter, weighted_blend
from .normalizers import min_max_normalize, z_score_normalize, get_stats
from .features import (
    extract_mean, extract_variance, extract_trend, 
    extract_peaks, extract_rms, classify_signal
)
from .scoring import calculate_quality_score, calculate_stability_index


@dataclass
class ProcessingConfig:
    """Configuration for signal processing."""
    mode: int = DEFAULT_MODE
    smooth_alpha: float = FILTER_ALPHA
    normalize: bool = True
    extract_features: bool = True
    window_size: int = WINDOW_SMALL


@dataclass
class SignalResult:
    """Result of signal processing."""
    original_length: int = 0
    processed_values: List[float] = field(default_factory=list)
    quality_score: float = 0.0
    stability: float = 0.0
    classification: str = "unknown"
    features: Dict[str, float] = field(default_factory=dict)


def _apply_preprocessing(values: List[float], config: ProcessingConfig) -> List[float]:
    """Apply preprocessing based on mode."""
    if config.mode == MODE_FAST:
        # Fast mode: just moving average
        return moving_average(values, 2)
    elif config.mode == MODE_ACCURATE:
        # Accurate mode: exponential smooth + moving average blend
        smoothed = exponential_smooth(values, config.smooth_alpha)
        averaged = moving_average(values, config.window_size)
        return weighted_blend(smoothed, averaged, 0.3)
    else:
        # Balanced mode: exponential smoothing
        return exponential_smooth(values, config.smooth_alpha)


def _apply_normalization(values: List[float], config: ProcessingConfig) -> List[float]:
    """Apply normalization if enabled."""
    if not config.normalize:
        return values
    return min_max_normalize(values, 0.0, 100.0)


def _extract_all_features(values: List[float]) -> Dict[str, float]:
    """Extract all features from processed signal."""
    return {
        'mean': round(extract_mean(values), 4),
        'variance': round(extract_variance(values), 4),
        'trend': round(extract_trend(values), 4),
        'peaks': float(extract_peaks(values)),
        'rms': round(extract_rms(values), 4),
    }


def _calculate_composite_score(values: List[float], features: Dict[str, float]) -> float:
    """Calculate composite score from values and features.

    Simply returns the quality score from the base calculation.
    """
    return calculate_quality_score(values)


def process_signal(values: List[float], 
                   config: Optional[ProcessingConfig] = None) -> SignalResult:
    """Process a signal through the complete pipeline.
    
    Pipeline stages:
    1. Preprocessing (smoothing based on mode)
    2. Normalization (optional, scales to 0-100)
    3. Feature extraction
    4. Scoring and classification
    
    Args:
        values: Input signal values
        config: Processing configuration (optional)
    
    Returns:
        SignalResult with processed values and metrics
    """
    if config is None:
        config = ProcessingConfig()
    
    result = SignalResult()
    result.original_length = len(values)
    
    if not values:
        return result
    
    # Stage 1: Preprocessing
    processed = _apply_preprocessing(values, config)
    
    # Stage 2: Normalization
    processed = _apply_normalization(processed, config)
    result.processed_values = [round(v, 4) for v in processed]
    
    # Stage 3: Feature extraction
    if config.extract_features:
        result.features = _extract_all_features(processed)
    
    # Stage 4: Scoring and classification
    result.quality_score = _calculate_composite_score(processed, result.features)
    result.stability = calculate_stability_index(processed)
    result.classification = classify_signal(processed)
    
    return result


def analyze_batch(signals: List[List[float]], 
                  config: Optional[ProcessingConfig] = None) -> Dict[str, Any]:
    """Analyze a batch of signals.
    
    Returns aggregate statistics across all signals.
    """
    if not signals:
        return {'count': 0, 'avg_score': 0.0, 'classifications': {}}
    
    results = [process_signal(s, config) for s in signals]
    
    scores = [r.quality_score for r in results]
    classifications = {}
    for r in results:
        classifications[r.classification] = classifications.get(r.classification, 0) + 1
    
    return {
        'count': len(signals),
        'avg_score': round(sum(scores) / len(scores), 2),
        'min_score': min(scores),
        'max_score': max(scores),
        'classifications': classifications,
        'total_stability': round(sum(r.stability for r in results) / len(results), 4),
    }


# Utility functions for common patterns

def quick_score(values: List[float]) -> float:
    """Quick scoring without full processing."""
    config = ProcessingConfig(mode=MODE_FAST, extract_features=False)
    result = process_signal(values, config)
    return result.quality_score


def detailed_analysis(values: List[float]) -> SignalResult:
    """Detailed analysis with accurate mode."""
    config = ProcessingConfig(mode=MODE_ACCURATE, window_size=WINDOW_LARGE)
    return process_signal(values, config)

