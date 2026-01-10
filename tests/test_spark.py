import pytest
from src.spark import spark


class TestSpark:
    """Test cases for spark function."""
    
    def test_small_input(self):
        result = spark(5)
        assert result == 20.0
    
    def test_medium_input(self):
        result = spark(10)
        assert result == 35.0
    
    def test_large_input(self):
        result = spark(20)
        assert result == 65.0

