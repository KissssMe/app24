import pytest
from src.flow import flow


class TestFlow:
    """Test cases for flow function."""
    
    def test_small_input(self):
        result = flow(5)
        assert result == 30.0
    
    def test_medium_input(self):
        result = flow(10)
        assert result == 40.0
    
    def test_large_input(self):
        result = flow(20)
        assert result == 60.0

