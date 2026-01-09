# Tests for transformer module

import pytest
from src.transformer import transform


class TestTransform:
    """Test cases for transform function."""
    
    def test_basic_transform_hello(self):
        """Test basic transformation."""
        result = transform("hello")
        assert result == "hillu"
    
    def test_basic_transform_world(self):
        """Test another basic case."""
        result = transform("world")
        assert result == "wurld"
    
    def test_empty_string(self):
        """Test empty input."""
        result = transform("")
        assert result == ""

