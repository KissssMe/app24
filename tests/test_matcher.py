# Tests for matcher module

import pytest
from src.matcher import weighted_match, similarity_score


class TestWeightedMatch:
    """Test cases for weighted_match function."""
    
    def test_identical_short(self):
        """Test with identical short strings."""
        # "ab" vs "ab": position 0 matches (weight 1), position 1 matches (weight 2)
        # Total: 1 + 2 = 3
        result = weighted_match("ab", "ab")
        assert result == 3
    
    def test_partial_match(self):
        """Test with partial match."""
        # "ab" vs "ax": position 0 matches (weight 1), position 1 differs
        # Total: 1
        result = weighted_match("ab", "ax")
        assert result == 1
    
    def test_no_match(self):
        """Test with no matches."""
        # "ab" vs "xy": no positions match
        result = weighted_match("ab", "xy")
        assert result == 0
    
    def test_longer_string(self):
        """Test with longer string."""
        # "abcd" vs "abxd": positions 0,1,3 match
        # Weights: 1 + 2 + 4 = 7
        result = weighted_match("abcd", "abxd")
        assert result == 7
    
    def test_empty_strings(self):
        """Test with empty strings."""
        result = weighted_match("", "")
        assert result == 0


class TestSimilarityScore:
    """Test cases for similarity_score function."""
    
    def test_identical_strings(self):
        """Test similarity of identical strings."""
        # "ab" identical: weighted_match = 3, max_possible = 3
        # similarity = 3/3 * 100 = 100.0
        result = similarity_score("ab", "ab")
        assert result == 100.0
    
    def test_partial_similarity(self):
        """Test partial similarity."""
        # "ab" vs "ax": weighted_match = 1, max_possible = 3
        # similarity = 1/3 * 100 ≈ 33.33
        result = similarity_score("ab", "ax")
        assert abs(result - 33.333333) < 0.001
    
    def test_no_similarity(self):
        """Test zero similarity."""
        # "ab" vs "xy": weighted_match = 0, max_possible = 3
        # similarity = 0/3 * 100 = 0.0
        result = similarity_score("ab", "xy")
        assert result == 0.0

