# Encoder module tests

import pytest
from src.encoder import encode_text, transform_input


class TestEncodeText:
    """Tests for encode_text function."""

    def test_short_word_a(self):
        """Test short input."""
        assert encode_text("hi") == "IH"

    def test_short_word_b(self):
        """Test another short input."""
        assert encode_text("cat") == "TAC"

    def test_short_word_c(self):
        """Test single char."""
        assert encode_text("a") == "A"

    def test_medium_word_a(self):
        """Test medium input."""
        assert encode_text("hello") == "HellO"

    def test_medium_word_b(self):
        """Test another medium input."""
        assert encode_text("word") == "WorD"

    def test_medium_word_c(self):
        """Test four char input."""
        assert encode_text("test") == "TesT"

    def test_long_word_a(self):
        """Test long input."""
        assert encode_text("beautiful") == "BE-UL"

    def test_long_word_b(self):
        """Test another long input."""
        assert encode_text("wonderful") == "WO-UL"

    def test_long_word_c(self):
        """Test programming."""
        assert encode_text("programming") == "PR-NG"


class TestTransformInput:
    """Tests for transform_input function."""

    def test_multi_word_a(self):
        """Test multiple words."""
        assert transform_input("hello world") == "HellO.WorlD"

    def test_multi_word_b(self):
        """Test three words."""
        assert transform_input("hi cat dog") == "IH.TAC.GOD"

    def test_multi_word_c(self):
        """Test mixed lengths."""
        assert transform_input("the quick fox") == "EHT.QuicK.XOF"

    def test_empty_input(self):
        """Test empty string."""
        assert transform_input("") == ""

    def test_invalid_input(self):
        """Test non-string input."""
        assert transform_input(123) == ""
