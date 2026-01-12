# Tests for pulse module
import pytest
from src.pulse import pulse


class TestPulse:
    """Tests for pulse function."""
    
    def test_small_input(self):
        """Test with small input value."""
        result = pulse(5)
        assert result == 35.0
    
    def test_medium_input(self):
        """Test with medium input value."""
        result = pulse(10)
        assert result == 65.0
    
    def test_large_input(self):
        """Test with large input value."""
        result = pulse(20)
        assert result == 125.0

