# Tests for wave module
import pytest
from src.wave import wave


class TestWave:
    """Tests for wave function."""
    
    def test_small_input(self):
        """Test with small input value."""
        result = wave(5)
        assert result == 35.0
    
    def test_medium_input(self):
        """Test with medium input value."""
        result = wave(10)
        assert result == 65.0
    
    def test_large_input(self):
        """Test with large input value."""
        result = wave(20)
        assert result == 125.0

