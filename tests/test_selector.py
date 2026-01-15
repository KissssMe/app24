# Selector tests
import pytest
from src.selector import match, check_match


class TestMatch:
    def test_case_01(self):
        assert match(15, 5, 0, 0) == True
    
    def test_case_02(self):
        assert match(20, 3, 0, 0) == True
    
    def test_case_03(self):
        assert match(15, 7, 0, 0) == True
    
    def test_case_04(self):
        assert match(14, 5, 0, 0) == False
    
    def test_case_05(self):
        assert match(15, 8, 0, 0) == False
    
    def test_case_06(self):
        assert match(15, 9, 0, 0) == False
    
    def test_case_07(self):
        assert match(0, 0, 10, 0) == True
    
    def test_case_08(self):
        assert match(0, 0, 17, 0) == True
    
    def test_case_09(self):
        assert match(0, 0, 24, 0) == True
    
    def test_case_10(self):
        assert match(0, 0, 9, 0) == False
    
    def test_case_11(self):
        assert match(0, 0, 11, 0) == False
    
    def test_case_12(self):
        assert match(0, 0, 0, 42) == True
    
    def test_case_13(self):
        assert match(0, 0, 0, 41) == False
    
    def test_case_14(self):
        assert match(0, 0, 0, 43) == False
    
    def test_case_15(self):
        assert match(10, 15, 0, 0) == True
    
    def test_case_16(self):
        assert match(20, 5, 0, 0) == True
    
    def test_case_17(self):
        assert match(5, 20, 0, 0) == True
    
    def test_case_18(self):
        assert match(12, 13, 0, 0) == True
    
    def test_case_19(self):
        assert match(10, 14, 0, 0) == False
    
    def test_case_20(self):
        assert match(11, 13, 0, 0) == False


class TestCheckMatch:
    def test_tuple_match(self):
        assert check_match((15, 5, 0, 0)) == True
    
    def test_tuple_no_match(self):
        assert check_match((14, 8, 9, 41)) == False
    
    def test_invalid_length(self):
        assert check_match((1, 2, 3)) == False



