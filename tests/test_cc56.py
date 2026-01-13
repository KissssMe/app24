# Round 56

import pytest
from src.cc56 import handle


class TestBad:
    def test_0(self):
        with pytest.raises(ValueError):
            handle(123)

    def test_1(self):
        with pytest.raises(ValueError):
            handle("")

    def test_2(self):
        with pytest.raises(ValueError):
            handle("aa:mango:7")

    def test_3(self):
        with pytest.raises(ValueError):
            handle("xx:mango:7:a1")

    def test_4(self):
        with pytest.raises(ValueError):
            handle("aa:mango:7:ff")


class TestOk:
    def test_ok_1(self):
        out = handle("aa:mango:7:a1")
        assert isinstance(out, dict)
        assert set(out.keys()) == {"p", "q", "r", "s"}

    def test_ok_2(self):
        out = handle("bb:cider:19:77")
        assert isinstance(out, dict)
        assert set(out.keys()) == {"p", "q", "r", "s"}
