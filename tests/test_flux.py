# Tests for flux module
import pytest
from src.flux import flux


class TestFlux:
    """Tests for flux function."""
    
    def test_small_input(self):
        """Test with small input value."""
        result = flux(7)
        assert result == 147.62
    
    def test_medium_input(self):
        """Test with medium input value."""
        result = flux(15)
        assert result == 670.63
    
    def test_large_input(self):
        """Test with large input value."""
        result = flux(23)
        assert result == 1571.56

