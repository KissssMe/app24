# Tests for enigma encoding module

import pytest
from src.enigma import encode, encode_char


class TestEncode:
    """Test cases for encode function."""
    
    def test_hello(self):
        result = encode("hello")
        assert result == 72
    
    def test_world(self):
        result = encode("world")
        assert result == 66
    
    def test_test(self):
        result = encode("test")
        assert result == 80
    
    def test_abc(self):
        result = encode("abc")
        assert result == 18
    
    def test_xyz(self):
        result = encode("xyz")
        assert result == 9


class TestEncodeChar:
    """Test cases for encode_char function."""
    
    def test_single_char_a(self):
        result = encode_char("a")
        assert result == 5
    
    def test_single_char_z(self):
        result = encode_char("z")
        assert result == 4
