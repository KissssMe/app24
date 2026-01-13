# Encoder module tests

import pytest
from src.encoder import encode_text, transform_input


class TestEncodeText:
    """Tests for encode_text function."""

    def test_short_a(self):
        """Test case A."""
        assert encode_text("hi") == "IH"

    def test_short_b(self):
        """Test case B."""
        assert encode_text("cat") == "TAC"

    def test_short_c(self):
        """Test case C."""
        assert encode_text("a") == "A"

    def test_medium_a(self):
        """Test case D."""
        assert encode_text("hello") == "HellO"

    def test_medium_b(self):
        """Test case E."""
        assert encode_text("word") == "WorD"

    def test_medium_c(self):
        """Test case F."""
        assert encode_text("test") == "TesT"

    def test_long_a(self):
        """Test case G."""
        assert encode_text("beautiful") == "BE-UL"

    def test_long_b(self):
        """Test case H."""
        assert encode_text("wonderful") == "WO-UL"


class TestTransformInput:
    """Tests for transform_input function."""

    def test_multi_a(self):
        """Test case I."""
        assert transform_input("hello world") == "HellO.WorlD"

    def test_multi_b(self):
        """Test case J."""
        assert transform_input("hi cat dog") == "IH.TAC.GOD"

    def test_empty(self):
        """Test empty input."""
        assert transform_input("") == ""

    def test_invalid(self):
        """Test invalid input."""
        assert transform_input(123) == ""
