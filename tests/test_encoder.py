# Tests for encoder module

import pytest
from src.encoder import encode_text, encode_batch


class TestEncodeText:
    """Tests for encode_text function."""
    
    def test_short_word(self):
        """Short word encoding."""
        assert encode_text("hi") == "HI"
    
    def test_short_words(self):
        """Multiple short words."""
        assert encode_text("hi to you") == "HI.TO.YOU"
    
    def test_medium_word(self):
        """Medium length word encoding."""
        assert encode_text("hello") == "Hello"
    
    def test_medium_words(self):
        """Multiple medium words."""
        assert encode_text("hello world") == "Hello.World"
    
    def test_long_word(self):
        """Long word encoding."""
        assert encode_text("wonderful") == "WONful"
    
    def test_long_words(self):
        """Multiple long words."""
        assert encode_text("beautiful amazing") == "BEAful.AMAing"
    
    def test_mixed_lengths(self):
        """Mixed length words."""
        assert encode_text("hi hello wonderful") == "HI.Hello.WONful"
    
    def test_another_mixed(self):
        """Another mixed test."""
        assert encode_text("a test string here") == "A.Test.String.Here"


class TestEncodeBatch:
    """Tests for encode_batch function."""
    
    def test_batch_simple(self):
        """Simple batch encoding."""
        result = encode_batch(["hi", "hello"])
        assert result == ["HI", "Hello"]
    
    def test_batch_mixed(self):
        """Batch with mixed lengths."""
        result = encode_batch(["hi world", "wonderful day"])
        assert result == ["HI.World", "WONful.DAY"]

