# Round 57: type-satisfaction scenario

import pytest
from src.cc57 import build


class TestType:
    def test_a(self):
        out = build("alpha")
        assert isinstance(out, dict)

    def test_b(self):
        out = build(123)
        assert isinstance(out, dict)

    def test_c(self):
        out = build("")
        assert isinstance(out, dict)

    def test_d(self):
        out = build(None)
        assert isinstance(out, dict)
