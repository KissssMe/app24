# Tests for calc module
import pytest
from src.calc import evaluate


class TestEvaluate:
    
    def test_mode_a(self):
        assert evaluate(42, 0) == 123
    
    def test_mode_b(self):
        assert evaluate(100, 1) == 288
    
    def test_mode_c(self):
        assert evaluate(77, 2) == 210

