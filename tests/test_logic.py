# Tests for logic validation module

import pytest
from src.logic import validate, check_condition


class TestValidate:
    
    def test_case_1(self):
        """All conditions met."""
        assert validate(15, 2, 20, 1) == True
    
    def test_case_2(self):
        """Second condition via first path."""
        assert validate(11, 3, 10, 0) == True
    
    def test_case_3(self):
        """First condition boundary."""
        assert validate(10, 4, 16, 5) == False
    
    def test_case_4(self):
        """Second condition via alternate path."""
        assert validate(12, 6, 18, 0) == True
    
    def test_case_5(self):
        """First condition fails."""
        assert validate(8, 2, 20, 3) == False


class TestCheckCondition:
    
    def test_valid(self):
        assert check_condition(15, 2, 20, 1) == "VALID"
    
    def test_invalid(self):
        assert check_condition(8, 2, 20, 3) == "INVALID"
