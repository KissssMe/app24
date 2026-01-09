import pytest
from src.enigma import xa, xb, xc, xd


class TestXA:
    def test_1(self):
        assert xa(123) == 6
    
    def test_2(self):
        assert xa(99) == 18


class TestXB:
    def test_1(self):
        assert xb("hello") == 2
    
    def test_2(self):
        assert xb("AEIOU") == 5


class TestXC:
    def test_1(self):
        assert xc([1, 5, 3]) == 4
    
    def test_2(self):
        assert xc([10, 20, 30]) == 20


class TestXD:
    def test_1(self):
        assert xd(3, 4) == 7
    
    def test_2(self):
        assert xd(10, 5) == 15

