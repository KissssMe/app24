# Tests for pulse module
import pytest
from src.pulse import pulse


class TestPulse:
    """Tests for pulse function."""
    
    def test_input_5(self):
        """Test with input value 5."""
        result = pulse(5)
        assert result == 36.25
    
    def test_input_10(self):
        """Test with input value 10."""
        result = pulse(10)
        assert result == 55.0
    
    def test_input_20(self):
        """Test with input value 20."""
        result = pulse(20)
        assert result == 92.5
    
    def test_input_8(self):
        """Test with input value 8."""
        result = pulse(8)
        assert result == 47.5
    
    def test_input_15(self):
        """Test with input value 15."""
        result = pulse(15)
        assert result == 73.75
