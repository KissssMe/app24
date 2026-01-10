import pytest
from src.drift import drift


class TestDrift:
    """Test cases for drift function."""
    
    def test_small_input(self):
        result = drift(5)
        assert result == 30.0
    
    def test_medium_input(self):
        result = drift(10)
        assert result == 40.0
    
    def test_large_input(self):
        result = drift(20)
        assert result == 60.0

