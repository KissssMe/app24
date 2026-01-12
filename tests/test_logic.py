# Tests for logic validation module

import pytest
from src.logic import validate, check_condition


class TestValidate:
    
    def test_case_1(self):
        assert validate(15, 2, 0, -1) == True
    
    def test_case_2(self):
        assert validate(0, 0, 20, 0) == True
    
    def test_case_3(self):
        assert validate(-5, 8, 10, 7) == True
    
    def test_case_4(self):
        assert validate(5, 8, 10, 3) == False
    
    def test_case_5(self):
        assert validate(8, 6, 12, 5) == False
    
    def test_case_6(self):
        assert validate(12, 2, 5, 3) == True
    
    def test_case_7(self):
        assert validate(3, 6, 18, 2) == True


class TestCheckCondition:
    
    def test_valid(self):
        assert check_condition(15, 2, 0, -1) == "VALID"
    
    def test_invalid(self):
        assert check_condition(5, 8, 10, 3) == "INVALID"
