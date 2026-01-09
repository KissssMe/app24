# Tests for algo module
import pytest
from src.algo import run


class TestRun:
    
    def test_input_12(self):
        assert run(12) == 211.25
    
    def test_input_35(self):
        assert run(35) == 473.42
    
    def test_input_67(self):
        assert run(67) == 1177.6

