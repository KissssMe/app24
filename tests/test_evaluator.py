# Tests for expression evaluator

import pytest
from src.evaluator import evaluate


class TestEvaluate:
    """Test cases for evaluate function."""
    
    def test_addition(self):
        """Test simple addition."""
        result = evaluate("3 + 5")
        assert result == 8
    
    def test_subtraction(self):
        """Test simple subtraction."""
        result = evaluate("10 - 4")
        assert result == 6
    
    def test_multiplication(self):
        """Test simple multiplication."""
        result = evaluate("2 * 3")
        assert result == 6
    
    def test_division(self):
        """Test simple division."""
        result = evaluate("10 / 2")
        assert result == 5.0
    
    def test_operator_precedence(self):
        """Test that * has higher precedence than +."""
        # 3 + 5 * 2 = 3 + 10 = 13
        result = evaluate("3 + 5 * 2")
        assert result == 13
    
    def test_parentheses(self):
        """Test parentheses override precedence."""
        # (3 + 5) * 2 = 8 * 2 = 16
        result = evaluate("(3 + 5) * 2")
        assert result == 16
    
    def test_complex_expression(self):
        """Test more complex expression."""
        # 10 - 2 * 3 = 10 - 6 = 4
        result = evaluate("10 - 2 * 3")
        assert result == 4

