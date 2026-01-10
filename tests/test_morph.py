# Tests for morph module
import pytest
from src.morph import morph


class TestMorph:
    """Tests for morph function."""
    
    def test_standard_small(self):
        """Test standard mode with small value."""
        result = morph(5.0, mode=0)
        assert result == 6.9
    
    def test_standard_medium(self):
        """Test standard mode with medium value."""
        result = morph(8.0, mode=0)
        assert result == 13.92
    
    def test_enhanced_large(self):
        """Test enhanced mode with large value."""
        result = morph(12.0, mode=1)
        assert result == 31.15

