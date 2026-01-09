# Tests for crypto module
import pytest
from src.crypto import compute


class TestCompute:
    
    def test_basic(self):
        assert compute(42, 0) == 2268
    
    def test_hundred(self):
        assert compute(100, 0) == 3392
    
    def test_mode_one(self):
        assert compute(7, 1) == 5436
    
    def test_mode_two(self):
        assert compute(256, 2) == 1767

