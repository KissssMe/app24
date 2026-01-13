# Sequence generator module tests

import pytest
from src.seqgen import get_value, compute_seq


class TestGetValue:
    """Tests for get_value function."""

    def test_index_0(self):
        """Test index 0."""
        assert get_value(0) == 3

    def test_index_1(self):
        """Test index 1."""
        assert get_value(1) == 6

    def test_index_2(self):
        """Test index 2."""
        assert get_value(2) == 11

    def test_index_3(self):
        """Test index 3."""
        assert get_value(3) == 18

    def test_index_4(self):
        """Test index 4."""
        assert get_value(4) == 27

    def test_negative_index(self):
        """Test negative index."""
        assert get_value(-1) is None

    def test_invalid_type(self):
        """Test invalid type."""
        assert get_value("abc") is None


class TestComputeSeq:
    """Tests for compute_seq function."""

    def test_range_0_2(self):
        """Test range 0 to 2."""
        assert compute_seq(0, 2) == [3, 6, 11]

    def test_range_2_4(self):
        """Test range 2 to 4."""
        assert compute_seq(2, 4) == [11, 18, 27]

    def test_invalid_range(self):
        """Test invalid range."""
        assert compute_seq(5, 3) == []

    def test_negative_start(self):
        """Test negative start."""
        assert compute_seq(-1, 2) == []
