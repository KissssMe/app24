# Tests for signal processing pipeline
import pytest
from src.signal.pipeline import process_signal, analyze_batch, ProcessingConfig
from src.signal.constants import MODE_FAST, MODE_ACCURATE, MODE_BALANCED


class TestProcessSignal:
    """Tests for process_signal function."""
    
    def test_simple_increasing_signal(self):
        """Test with simple increasing values."""
        values = [10.0, 20.0, 30.0, 40.0, 50.0]
        result = process_signal(values)
        
        assert result.quality_score == 26.29
        assert result.stability == 0.6238
        assert result.classification == "trending"
    
    def test_oscillating_signal(self):
        """Test with oscillating values."""
        values = [50.0, 30.0, 70.0, 20.0, 80.0, 40.0]
        result = process_signal(values)
        
        assert result.quality_score == 35.87
        assert result.stability == 0.6312
        assert result.classification == "normal"
    
    def test_stable_signal(self):
        """Test with stable values."""
        values = [45.0, 46.0, 44.0, 45.0, 46.0, 45.0]
        result = process_signal(values)
        
        assert result.quality_score == 38.08
        assert result.stability == 0.6447
        assert result.classification == "normal"
    
    def test_high_values(self):
        """Test with high value signal."""
        values = [80.0, 85.0, 90.0, 88.0, 92.0]
        result = process_signal(values)
        
        assert result.quality_score == 29.94
        assert result.stability == 0.6519
        assert result.classification == "trending"
    
    def test_decreasing_signal(self):
        """Test with decreasing values."""
        values = [100.0, 80.0, 60.0, 40.0, 20.0]
        result = process_signal(values)
        
        assert result.quality_score == 28.16
        assert result.stability == 0.64
        assert result.classification == "trending"
    
    def test_empty_signal(self):
        """Test with empty input."""
        values = []
        result = process_signal(values)
        
        assert result.quality_score == 0.0
        assert result.classification == "unknown"
    
    def test_single_value(self):
        """Test with single value."""
        values = [55.0]
        result = process_signal(values)
        
        assert result.quality_score == 68.0
        assert result.stability == 1.0


class TestProcessSignalWithConfig:
    """Tests for process_signal with custom configurations."""
    
    def test_mode_fast(self):
        """Test with MODE_FAST configuration."""
        config = ProcessingConfig(mode=MODE_FAST)
        values = [25.0, 50.0, 75.0, 100.0]
        result = process_signal(values, config)
        
        assert result.quality_score == 21.35
        assert result.stability == 0.6064
    
    def test_mode_accurate(self):
        """Test with MODE_ACCURATE configuration."""
        config = ProcessingConfig(mode=MODE_ACCURATE, window_size=3)
        values = [20.0, 40.0, 60.0, 40.0, 20.0]
        result = process_signal(values, config)
        
        assert result.quality_score == 34.27
        assert abs(result.features['mean'] - 53.8687) < 0.001


class TestAnalyzeBatch:
    """Tests for analyze_batch function."""
    
    def test_batch_analysis(self):
        """Test batch analysis."""
        batch = [
            [10.0, 20.0, 30.0],
            [50.0, 50.0, 50.0],
            [90.0, 85.0, 80.0],
        ]
        result = analyze_batch(batch)
        
        assert result['count'] == 3
        assert result['avg_score'] == 33.34
        assert result['min_score'] == 15.25
        assert result['max_score'] == 68.0
    
    def test_empty_batch(self):
        """Test with empty batch."""
        result = analyze_batch([])
        
        assert result['count'] == 0
        assert result['avg_score'] == 0.0

