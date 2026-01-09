# Tests for statistics analysis module

import pytest
from src.stats import run_analysis, quick_stats


class TestQuickStats:
    """Test cases for quick_stats function."""
    
    def test_basic_stats(self):
        """Test basic statistics calculation."""
        result = quick_stats([10, 20, 30, 40, 50])
        assert result['count'] == 5
        assert result['sum'] == 150
        assert result['mean'] == 30.0
        assert result['min'] == 10
        assert result['max'] == 50
    
    def test_empty_list(self):
        """Test with empty list."""
        result = quick_stats([])
        assert result['count'] == 0
        assert result['mean'] == 0.0
    
    def test_filters_invalid(self):
        """Test that invalid values are filtered."""
        result = quick_stats([10, None, 20, -5, 30])
        assert result['count'] == 3
        assert result['sum'] == 60


class TestRunAnalysis:
    """Test cases for run_analysis function."""
    
    def test_single_category(self):
        """Test analysis with single category."""
        data = [
            {'category': 'A', 'value': 100},
            {'category': 'A', 'value': 100},
        ]
        result = run_analysis(data, baseline=100)
        
        assert result['summary']['total_items'] == 2
        assert result['summary']['category_count'] == 1
        assert len(result['categories']) == 1
        
        cat_a = result['categories'][0]
        assert cat_a['category'] == 'A'
        assert cat_a['mean'] == 100.0
        assert cat_a['performance_score'] == 100.0
        assert cat_a['rating'] == 'Good'
    
    def test_multiple_categories(self):
        """Test analysis with multiple categories."""
        data = [
            {'category': 'A', 'value': 120},
            {'category': 'A', 'value': 120},
            {'category': 'B', 'value': 80},
            {'category': 'B', 'value': 80},
        ]
        result = run_analysis(data, baseline=100)
        
        assert result['summary']['total_items'] == 4
        assert result['summary']['category_count'] == 2
        
        categories = {c['category']: c for c in result['categories']}
        
        assert categories['A']['mean'] == 120.0
        assert categories['A']['performance_score'] == 120.0
        assert categories['A']['rating'] == 'Excellent'
        
        assert categories['B']['mean'] == 80.0
        assert categories['B']['performance_score'] == 80.0
        assert categories['B']['rating'] == 'Average'
    
    def test_overall_score(self):
        """Test overall score calculation."""
        data = [
            {'category': 'A', 'value': 100},
            {'category': 'B', 'value': 100},
        ]
        result = run_analysis(data, baseline=100)
        
        assert result['overall_score'] == 100.0
    
    def test_rating_boundary(self):
        """Test rating at exact boundary (score = 100)."""
        data = [
            {'category': 'X', 'value': 50},
            {'category': 'X', 'value': 50},
        ]
        # baseline=50, mean=50, so score should be 100.0
        result = run_analysis(data, baseline=50)
        
        cat = result['categories'][0]
        assert cat['performance_score'] == 100.0
        assert cat['rating'] == 'Good'  # 100 should be "Good", not "Average"
    
    def test_underperformer_rating(self):
        """Test rating for underperformer."""
        data = [
            {'category': 'Y', 'value': 60},
        ]
        # baseline=100, mean=60, so score should be 60.0
        result = run_analysis(data, baseline=100)
        
        cat = result['categories'][0]
        assert cat['performance_score'] == 60.0
        assert cat['rating'] == 'Below Average'

