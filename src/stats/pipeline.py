# Main analysis pipeline

from typing import List, Dict, Any, Optional
from .collectors import collect_by_category, preprocess_values
from .aggregators import aggregate_all, aggregate_groups, AggregateResult
from .analyzers import analyze_all_categories, calculate_overall_score, AnalysisResult
from .reporters import generate_report, Report, report_to_dict


def run_analysis(data: List[Dict[str, Any]], 
                 baseline: float = 100.0,
                 title: str = "Analysis Report") -> Dict[str, Any]:
    """
    Run complete analysis pipeline on categorized data.
    
    Pipeline stages:
    1. Collect and group data by category
    2. Aggregate statistics for each category
    3. Analyze performance relative to baseline
    4. Generate formatted report
    
    Args:
        data: List of dicts with 'category' and 'value' keys
        baseline: Baseline value for performance scoring
        title: Report title
        
    Returns:
        Report as dictionary
        
    Example:
        data = [
            {'category': 'A', 'value': 100},
            {'category': 'A', 'value': 120},
            {'category': 'B', 'value': 80},
        ]
        result = run_analysis(data, baseline=100)
    """
    # Stage 1: Collect
    grouped = collect_by_category(data)
    
    # Stage 2: Aggregate
    aggregated = aggregate_groups(grouped)
    
    # Stage 3: Analyze
    analyzed = analyze_all_categories(aggregated, baseline)
    overall = calculate_overall_score(analyzed)
    
    # Stage 4: Report
    report = generate_report(analyzed, overall, title)
    
    return report_to_dict(report)


def quick_stats(values: List[Any]) -> Dict[str, float]:
    """
    Quick statistics for a list of values.
    
    Args:
        values: List of numeric values
        
    Returns:
        Dict with count, sum, mean, min, max
    """
    cleaned = preprocess_values(values)
    
    if not cleaned:
        return {
            'count': 0,
            'sum': 0.0,
            'mean': 0.0,
            'min': 0.0,
            'max': 0.0,
        }
    
    agg = aggregate_all(cleaned)
    
    return {
        'count': agg.count,
        'sum': agg.total,
        'mean': agg.mean,
        'min': agg.min_val,
        'max': agg.max_val,
    }


def analyze_single_category(values: List[Any], 
                           category: str = "default",
                           baseline: float = 100.0) -> Dict[str, Any]:
    """
    Analyze a single category of values.
    """
    cleaned = preprocess_values(values)
    agg = aggregate_all(cleaned)
    
    from .analyzers import analyze_category
    result = analyze_category(category, agg, agg.count, baseline)
    
    return {
        'category': result.category,
        'count': result.count,
        'mean': result.mean,
        'performance_score': result.performance_score,
        'rating': result.rating,
    }

