# Tests for batch transformation

import pytest
from src.transformer import batch_encode, batch_decode


class TestBatchEncode:
    """Test cases for batch_encode function."""
    
    def test_batch_single_even(self):
        """Test single even-length string."""
        # "hi" has length 2 (even) -> forward transform
        result = batch_encode(["hi"])
        assert result == ["ho"]
    
    def test_batch_single_odd(self):
        """Test single odd-length string."""
        # "cat" has length 3 (odd) -> reverse transform (a->u)
        result = batch_encode(["cat"])
        assert result == ["cut"]
    
    def test_batch_mixed(self):
        """Test mixed even and odd length strings."""
        # "go" length 2 (even) -> forward: o->u -> "gu"
        # "hello" length 5 (odd) -> reverse: e->a, o->i -> "halli"
        result = batch_encode(["go", "hello"])
        assert result == ["gu", "halli"]
    
    def test_batch_empty_list(self):
        """Test empty list."""
        result = batch_encode([])
        assert result == []
    
    def test_batch_empty_strings(self):
        """Test list with empty string."""
        result = batch_encode([""])
        assert result == [""]


class TestBatchDecode:
    """Test cases for batch_decode function."""
    
    def test_decode_reverses_encode(self):
        """Decode should reverse encode."""
        original = ["hi", "cat"]
        encoded = batch_encode(original)
        decoded = batch_decode(encoded)
        assert decoded == original

