# Tests for logic validation module
# Correct logic: (a > 10 OR b < 5) AND (c > 15 OR d >= 0)

import pytest
from src.logic import validate, check_condition


class TestValidate:
    
    def test_case_1(self):
        """Both parts satisfied via first conditions."""
        # (15>10 OR 2<5) AND (20>15 OR 1>=0) = True
        assert validate(15, 2, 20, 1) == True
    
    def test_case_2(self):
        """Part1 via b<5, part2 via d>=0."""
        # (5>10 OR 2<5) AND (10>15 OR 0>=0) = True
        assert validate(5, 2, 10, 0) == True
    
    def test_case_3(self):
        """Neither part satisfied."""
        # (5>10 OR 6<5) AND (10>15 OR -1>=0) = False
        assert validate(5, 6, 10, -1) == False
    
    def test_case_4(self):
        """Part1 via a>10, part2 via d>=0."""
        # (11>10 OR 10<5) AND (14>15 OR 0>=0) = True
        assert validate(11, 10, 14, 0) == True
    
    def test_case_5(self):
        """Edge case: boundary values fail."""
        # (10>10 OR 5<5) AND (15>15 OR -1>=0) = False
        assert validate(10, 5, 15, -1) == False


class TestCheckCondition:
    
    def test_valid(self):
        assert check_condition(15, 2, 20, 1) == "VALID"
    
    def test_invalid(self):
        assert check_condition(5, 6, 10, -1) == "INVALID"
