# Tests for sequence processing module

import pytest
from src.sequence import process_sequence, aggregate_values


class TestProcessSequence:
    """Test cases for process_sequence function."""
    
    def test_mixed_values(self):
        """Test with mix of even and odd values."""
        # [1, 2, 3]: 1 is odd->2, 2 is even->4, 3 is odd->4
        result = process_sequence([1, 2, 3])
        assert result == [2, 4, 4]
    
    def test_all_even(self):
        """Test with all even values."""
        # [2, 4]: 2->4, 4->8
        result = process_sequence([2, 4])
        assert result == [4, 8]
    
    def test_all_odd(self):
        """Test with all odd values."""
        # [1, 3, 5]: 1->2, 3->4, 5->6
        result = process_sequence([1, 3, 5])
        assert result == [2, 4, 6]
    
    def test_empty(self):
        """Test empty list."""
        result = process_sequence([])
        assert result == []


class TestAggregateValues:
    """Test cases for aggregate_values function."""
    
    def test_simple_aggregate(self):
        """Test simple aggregation."""
        # [10, 20, 30]: even indices (0,2) sum = 40, odd indices (1) sum = 20
        # Result: 40 - 20 = 20
        result = aggregate_values([10, 20, 30])
        assert result == 20
    
    def test_single_element(self):
        """Test single element."""
        # [5]: even indices sum = 5, odd indices sum = 0
        # Result: 5 - 0 = 5
        result = aggregate_values([5])
        assert result == 5
    
    def test_two_elements(self):
        """Test two elements."""
        # [10, 3]: even indices (0) sum = 10, odd indices (1) sum = 3
        # Result: 10 - 3 = 7
        result = aggregate_values([10, 3])
        assert result == 7
    
    def test_empty(self):
        """Test empty list."""
        result = aggregate_values([])
        assert result == 0

