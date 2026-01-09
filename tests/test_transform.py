# Tests for transformer module

import pytest
from src.transformer import transform, reverse_transform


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
    
    def test_uppercase_vowels(self):
        """Test uppercase handling."""
        result = transform("HELLO")
        assert result == "HILLU"
    
    def test_mixed_case(self):
        """Test mixed case input."""
        result = transform("HeLLo")
        assert result == "HiLLu"


class TestReverseTransform:
    """Test cases for reverse_transform function."""
    
    def test_reverse_basic(self):
        """Test basic reverse transformation."""
        # reverse should undo transform: if transform(a)=e, then reverse(e)=a
        result = reverse_transform("hillu")
        assert result == "hello"
    
    def test_reverse_world(self):
        """Test reverse on another case."""
        result = reverse_transform("wurld") 
        assert result == "world"
    
    def test_reverse_empty(self):
        """Test reverse on empty string."""
        result = reverse_transform("")
        assert result == ""
    
    def test_reverse_uppercase(self):
        """Test reverse with uppercase."""
        result = reverse_transform("HILLU")
        assert result == "HELLO"
