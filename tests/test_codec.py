import pytest
from src.codec import proc_a, proc_b, proc_c, combine


class TestProcA:
    def test_case_1(self):
        assert proc_a(3) == 7
    
    def test_case_2(self):
        assert proc_a(5) == 11
    
    def test_zero(self):
        assert proc_a(0) == 1


class TestProcB:
    def test_case_1(self):
        assert proc_b(7) == 3
    
    def test_case_2(self):
        assert proc_b(11) == 5


class TestProcC:
    def test_case_1(self):
        assert proc_c([1, 2]) == 5
    
    def test_case_2(self):
        assert proc_c([3, 4]) == 25


class TestCombine:
    def test_case_1(self):
        assert combine(3, 14) == 14

