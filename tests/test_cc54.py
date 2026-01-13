# Round 54: exception-assertion scenario

import pytest
from src.cc54 import parse_claim


class TestInvalidTokens:
    def test_empty(self):
        with pytest.raises(ValueError):
            parse_claim("")

    def test_not_string(self):
        with pytest.raises(ValueError):
            parse_claim(123)

    def test_bad_format(self):
        with pytest.raises(ValueError):
            parse_claim("v1:alice:4")

    def test_unknown_version(self):
        with pytest.raises(ValueError):
            parse_claim("v9:alice:4:33")

    def test_bad_sig(self):
        with pytest.raises(ValueError):
            parse_claim("v1:alice:4:00")


class TestValidTokens:
    def test_valid_token_returns_dict(self):
        out = parse_claim("v1:alice:4:33")
        assert isinstance(out, dict)
        assert set(out.keys()) == {"v", "uid", "exp", "sig"}

    def test_valid_token_values(self):
        out = parse_claim("v1:alice:4:33")
        assert out["uid"] == "alice"
        assert out["v"] in ("v1", "v2")
