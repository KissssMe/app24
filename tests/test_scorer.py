# Scorer module tests

import pytest
from src.scorer import compute_score, get_rating


class TestComputeScore:
    """Tests for compute_score function."""

    def test_score_positive(self):
        """Score should be positive for positive value."""
        result = compute_score({"value": 50})
        assert result > 0

    def test_score_upper_bound(self):
        """Score should not exceed 100."""
        result = compute_score({"value": 80})
        assert result <= 100

    def test_score_lower_bound(self):
        """Score should not be negative."""
        result = compute_score({"value": 10})
        assert result >= 0

    def test_score_high_value_capped(self):
        """High value should be capped at 100."""
        result = compute_score({"value": 150})
        assert result <= 100

    def test_score_zero_value(self):
        """Zero value should give zero or positive score."""
        result = compute_score({"value": 0})
        assert result >= 0

    def test_score_in_range(self):
        """Score should be in valid range."""
        result = compute_score({"value": 60})
        assert 0 <= result <= 100


class TestGetRating:
    """Tests for get_rating function."""

    def test_rating_returns_string(self):
        """Rating should return a string."""
        result = get_rating({"value": 50})
        assert isinstance(result, str)

    def test_rating_valid_category(self):
        """Rating should be A, B, C, or D."""
        result = get_rating({"value": 70})
        assert result in ["A", "B", "C", "D"]

    def test_rating_not_empty(self):
        """Rating should not be empty."""
        result = get_rating({"value": 30})
        assert len(result) > 0

    def test_invalid_input(self):
        """Invalid input should return D rating."""
        result = get_rating("invalid")
        assert result == "D"
