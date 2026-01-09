# Tests for context-aware transformation

import pytest
from src.transformer import transform_isolated


class TestTransformIsolated:
    """Test cases for transform_isolated function."""
    
    def test_isolated_hello(self):
        """Test with all isolated vowels."""
        # h-e-l-l-o: e is isolated (neighbors h,l), o is isolated (neighbors l,none)
        result = transform_isolated("hello")
        assert result == "hillu"
    
    def test_isolated_queue(self):
        """Test with vowel cluster."""
        # q-u-e-u-e: all vowels are adjacent to other vowels
        # No isolated vowels -> no transformation
        result = transform_isolated("queue")
        assert result == "queue"
    
    def test_isolated_beautiful(self):
        """Test mixed isolated and clustered."""
        # b-e-a-u-t-i-f-u-l
        # e,a,u are clustered (indices 1,2,3)
        # i is isolated (neighbors t,f) -> transform i->o
        # u is isolated (neighbors f,l) -> transform u->a
        result = transform_isolated("beautiful")
        assert result == "beautofal"
    
    def test_isolated_empty(self):
        """Test empty string."""
        result = transform_isolated("")
        assert result == ""
    
    def test_isolated_no_vowels(self):
        """Test string without vowels."""
        result = transform_isolated("rhythm")
        assert result == "rhythm"

