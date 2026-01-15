# Test tax calculation

import unittest

from src.taxcalc import calculate_tax, calculate_total


class TestTaxCalculator(unittest.TestCase):
    """Test calculate_tax function."""

    def test_food_tax(self):
        """Food category should have 9% tax rate."""
        assert calculate_tax(100, "food") == 9.0
        assert calculate_tax(200, "food") == 18.0

    def test_book_tax(self):
        """Book category should be tax-free (0%)."""
        assert calculate_tax(100, "book") == 0.0
        assert calculate_tax(50, "book") == 0.0

    def test_electronics_tax(self):
        """Electronics category should have 13% tax rate."""
        assert calculate_tax(100, "electronics") == 13.0
        assert calculate_tax(1000, "electronics") == 130.0

    def test_other_tax(self):
        """Other categories should have 6% tax rate."""
        assert calculate_tax(100, "clothing") == 6.0
        assert calculate_tax(100, "furniture") == 6.0


class TestTotalCalculator(unittest.TestCase):
    """Test calculate_total function."""

    def test_food_total(self):
        """Food: 100 + 9% = 109."""
        assert calculate_total(100, "food") == 109.0

    def test_book_total(self):
        """Book: 100 + 0% = 100."""
        assert calculate_total(100, "book") == 100.0

    def test_electronics_total(self):
        """Electronics: 100 + 13% = 113."""
        assert calculate_total(100, "electronics") == 113.0
