# Tests for order validation module

import pytest
from src.order import validate, check_order


class TestValidate:
    
    def test_case_1(self):
        """Standard validation scenario."""
        assert validate(15, 2, 20, 1) == True
    
    def test_case_2(self):
        """First stage primary path."""
        assert validate(11, 3, 10, 0) == True
    
    def test_case_3(self):
        """Boundary case for first parameter."""
        assert validate(10, 5, 16, 5) == False
    
    def test_case_4(self):
        """Second stage alternate path."""
        assert validate(12, 6, 18, 0) == True
    
    def test_case_5(self):
        """First stage rejection."""
        assert validate(8, 6, 20, 3) == False


class TestCheckOrder:
    
    def test_accepted(self):
        assert check_order(15, 2, 20, 1) == "ACCEPTED"
    
    def test_rejected(self):
        assert check_order(8, 6, 20, 3) == "REJECTED"

