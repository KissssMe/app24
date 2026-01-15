# Tests for pricing module

import pytest
from src.pricing import get_price, calculate_total


class TestGetPrice:
    """Tests for get_price function."""
    
    def test_product_001(self):
        """Price calculation for P001."""
        result = get_price("P001", 100.0)
        assert result == 120.0
    
    def test_product_002(self):
        """Price calculation for P002."""
        result = get_price("P002", 100.0)
        assert result == 95.0
    
    def test_product_003(self):
        """Price calculation for P003."""
        result = get_price("P003", 100.0)
        assert result == 135.0
    
    def test_product_006(self):
        """Price calculation for P006."""
        result = get_price("P006", 200.0)
        assert result == 290.0
    
    def test_product_008(self):
        """Price calculation for P008."""
        result = get_price("P008", 50.0)
        assert result == 57.5


class TestCalculateTotal:
    """Tests for calculate_total function."""
    
    def test_single_item(self):
        """Total for single item."""
        items = [("P001", 100.0, 2)]
        result = calculate_total(items)
        assert result == 240.0
    
    def test_multiple_items(self):
        """Total for multiple items."""
        items = [
            ("P001", 100.0, 1),
            ("P003", 100.0, 1),
        ]
        result = calculate_total(items)
        assert result == 255.0



