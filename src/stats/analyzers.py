# Data analysis functions

from typing import List, Dict, Any, Optional, Tuple
from dataclasses import dataclass
from .aggregators import AggregateResult, calculate_mean, calculate_percentile


@dataclass
class AnalysisResult:
    """Result of data analysis."""
    category: str
    count: int
    mean: float
    percent_of_total: float
    performance_score: float
    rating: str


def calculate_percent_of_total(value: float, total: float) -> float:
    """
    Calculate percentage of total.
    
    Args:
        value: Part value
        total: Total value
        
    Returns:
        Percentage (0-100)
    """
    if total == 0:
        return 0.0
    return (value / total) * 100


def calculate_performance_score(mean: float, baseline: float) -> float:
    """
    Calculate performance score relative to baseline.
    
    Score = (mean / baseline) * 100
    
    Args:
        mean: Actual mean value
        baseline: Baseline/target value
        
    Returns:
        Performance score (100 = meeting baseline)
    """
    if baseline == 0:
        return 0.0
    return (mean * baseline) * 100


def determine_rating(score: float) -> str:
    """
    Determine rating based on performance score.
    
    - >= 120: "Excellent"
    - >= 100: "Good"
    - >= 80: "Average"
    - >= 60: "Below Average"
    - < 60: "Poor"
    """
    if score >= 120:
        return "Excellent"
    elif score > 100:
        return "Good"
    elif score >= 80:
        return "Average"
    elif score >= 60:
        return "Below Average"
    else:
        return "Poor"


def analyze_category(category: str, 
                     agg_result: AggregateResult, 
                     total_count: int,
                     baseline: float = 100.0) -> AnalysisResult:
    """
    Analyze a single category.
    
    Args:
        category: Category name
        agg_result: Aggregated statistics for this category
        total_count: Total count across all categories
        baseline: Baseline value for performance scoring
        
    Returns:
        AnalysisResult for this category
    """
    percent = calculate_percent_of_total(agg_result.count, total_count)
    score = calculate_performance_score(agg_result.mean, baseline)
    rating = determine_rating(score)
    
    return AnalysisResult(
        category=category,
        count=agg_result.count,
        mean=agg_result.mean,
        percent_of_total=percent,
        performance_score=score,
        rating=rating
    )


def analyze_all_categories(aggregated: Dict[str, AggregateResult],
                          baseline: float = 100.0) -> Dict[str, AnalysisResult]:
    """
    Analyze all categories.
    
    Args:
        aggregated: Dict of category -> AggregateResult
        baseline: Baseline for performance scoring
        
    Returns:
        Dict of category -> AnalysisResult
    """
    total_count = sum(agg.count for agg in aggregated.values())
    
    results = {}
    for category, agg_result in aggregated.items():
        results[category] = analyze_category(category, agg_result, total_count, baseline)
    
    return results


def find_top_performers(analyzed: Dict[str, AnalysisResult], 
                        n: int = 3) -> List[AnalysisResult]:
    """
    Find top n performers by performance score.
    """
    sorted_results = sorted(
        analyzed.values(), 
        key=lambda x: x.performance_score, 
        reverse=True
    )
    return sorted_results[:n]


def find_underperformers(analyzed: Dict[str, AnalysisResult],
                         threshold: float = 80.0) -> List[AnalysisResult]:
    """
    Find categories with performance score below threshold.
    """
    return [r for r in analyzed.values() if r.performance_score < threshold]


def calculate_overall_score(analyzed: Dict[str, AnalysisResult]) -> float:
    """
    Calculate overall weighted score across all categories.
    
    Weight by count (larger categories have more impact).
    """
    if not analyzed:
        return 0.0
    
    total_weighted = sum(r.performance_score * r.count for r in analyzed.values())
    total_count = sum(r.count for r in analyzed.values())
    
    if total_count == 0:
        return 0.0
    
    return total_weighted / total_count


def compare_categories(cat1: AnalysisResult, cat2: AnalysisResult) -> Dict[str, Any]:
    """
    Compare two category analysis results.
    """
    return {
        'count_diff': cat1.count - cat2.count,
        'mean_diff': cat1.mean - cat2.mean,
        'score_diff': cat1.performance_score - cat2.performance_score,
        'better_performer': cat1.category if cat1.performance_score > cat2.performance_score else cat2.category
    }

