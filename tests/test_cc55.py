# Round 55: exception-assertion scenario

import pytest
from src.cc55 import parse_token


class TestInvalid:
    def test_a(self):
        with pytest.raises(ValueError):
            parse_token(123)

    def test_b(self):
        with pytest.raises(ValueError):
            parse_token("")

    def test_c(self):
        with pytest.raises(ValueError):
            parse_token("v1:alice:7")

    def test_d(self):
        with pytest.raises(ValueError):
            parse_token("vx:alice:7:37")

    def test_e(self):
        with pytest.raises(ValueError):
            parse_token("v1:alice:7:90")


class TestValid:
    def test_ok_1(self):
        out = parse_token("v1:alice:7:37")
        assert isinstance(out, dict)
        assert set(out.keys()) == {"a", "b", "c", "d"}

    def test_ok_2(self):
        out = parse_token("v2:bravo:19:8b")
        assert isinstance(out, dict)
        assert set(out.keys()) == {"a", "b", "c", "d"}
