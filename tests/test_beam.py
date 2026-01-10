import pytest
from src.beam import beam


class TestBeam:
    """Test cases for beam function."""
    
    def test_small_input(self):
        result = beam(5)
        assert result == 20.0
    
    def test_medium_input(self):
        result = beam(10)
        assert result == 35.0
    
    def test_large_input(self):
        result = beam(20)
        assert result == 65.0

