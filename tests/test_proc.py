# Tests for proc module
import pytest
from src.proc import process


class TestProcess:
    
    def test_case_a(self):
        assert process(17) == 106
    
    def test_case_b(self):
        assert process(43) == 144
    
    def test_case_c(self):
        assert process(88) == 252

