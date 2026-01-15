# Tests for threshold checking module

import pytest
from src.threshold import check_status, check_level


class TestCheckStatus:
    """Test cases for check_status function."""
    
    def test_status_60(self):
        result = check_status(60)
        assert result == "PASS"
    
    def test_status_50(self):
        result = check_status(50)
        assert result == "PASS"
    
    def test_status_70(self):
        result = check_status(70)
        assert result == "PASS"


class TestCheckLevel:
    """Test cases for check_level function."""
    
    def test_level_60(self):
        result = check_level(60)
        assert result == "MEDIUM"
    
    def test_level_30(self):
        result = check_level(30)
        assert result == "LOW"
    
    def test_level_100(self):
        result = check_level(100)
        assert result == "HIGH"



