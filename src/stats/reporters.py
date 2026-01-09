# Report generation functions

from typing import List, Dict, Any, Optional
from dataclasses import dataclass, asdict
from .analyzers import AnalysisResult


@dataclass
class Report:
    """A complete analysis report."""
    title: str
    summary: Dict[str, Any]
    categories: List[Dict[str, Any]]
    overall_score: float
    generated: bool = True


def format_number(value: float, decimals: int = 2) -> float:
    """
    Format a number to specified decimal places.
    
    Args:
        value: Number to format
        decimals: Number of decimal places
        
    Returns:
        Rounded number
    """
    multiplier = 10 ** decimals
    return int(value * multiplier + 0.5) / multiplier


def format_percent(value: float) -> str:
    """Format a percentage value."""
    return f"{format_number(value, 1)}%"


def format_score(value: float) -> str:
    """Format a score value."""
    return f"{format_number(value, 0)}"


def analysis_to_dict(result: AnalysisResult) -> Dict[str, Any]:
    """
    Convert AnalysisResult to dictionary for reporting.
    """
    return {
        'category': result.category,
        'count': result.count,
        'mean': format_number(result.mean),
        'percent_of_total': format_number(result.percent_of_total, 1),
        'performance_score': format_number(result.performance_score, 1),
        'rating': result.rating
    }


def generate_summary(analyzed: Dict[str, AnalysisResult], 
                     overall_score: float) -> Dict[str, Any]:
    """
    Generate summary section of report.
    """
    total_count = sum(r.count for r in analyzed.values())
    category_count = len(analyzed)
    
    ratings = [r.rating for r in analyzed.values()]
    excellent_count = sum(1 for r in ratings if r == "Excellent")
    poor_count = sum(1 for r in ratings if r == "Poor")
    
    return {
        'total_items': total_count,
        'category_count': category_count,
        'overall_score': format_number(overall_score, 1),
        'excellent_categories': excellent_count,
        'poor_categories': poor_count,
    }


def generate_report(analyzed: Dict[str, AnalysisResult],
                    overall_score: float,
                    title: str = "Analysis Report") -> Report:
    """
    Generate a complete report from analysis results.
    
    Args:
        analyzed: Dict of category -> AnalysisResult
        overall_score: Overall performance score
        title: Report title
        
    Returns:
        Complete Report object
    """
    summary = generate_summary(analyzed, overall_score)
    
    categories = []
    for category, result in sorted(analyzed.items()):
        categories.append(analysis_to_dict(result))
    
    return Report(
        title=title,
        summary=summary,
        categories=categories,
        overall_score=format_number(overall_score, 1)
    )


def report_to_dict(report: Report) -> Dict[str, Any]:
    """Convert Report to plain dictionary."""
    return asdict(report)


def format_report_text(report: Report) -> str:
    """
    Format report as human-readable text.
    """
    lines = []
    lines.append(f"=== {report.title} ===")
    lines.append("")
    lines.append("Summary:")
    for key, value in report.summary.items():
        lines.append(f"  {key}: {value}")
    lines.append("")
    lines.append("Categories:")
    for cat in report.categories:
        lines.append(f"  {cat['category']}: score={cat['performance_score']}, rating={cat['rating']}")
    lines.append("")
    lines.append(f"Overall Score: {report.overall_score}")
    
    return "\n".join(lines)


def export_report_json(report: Report) -> str:
    """Export report as JSON string."""
    import json
    return json.dumps(report_to_dict(report), indent=2)

