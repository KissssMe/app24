# Tests for order flow module

import pytest
from src.orderflow import process_order, get_order_summary
from src.orderflow.api import reset


@pytest.fixture(autouse=True)
def reset_state():
    """Reset state before each test."""
    reset()
    yield
    reset()


class TestProcessOrder:
    """Test cases for process_order function."""
    
    def test_simple_order(self):
        """Test a simple order with one item."""
        result = process_order(
            items=[
                {'id': '1', 'name': 'Widget', 'price': 100.0, 'quantity': 1}
            ],
            customer={'id': 'C1', 'name': 'John', 'email': 'john@test.com'}
        )
        
        assert result['success'] is True
        assert result['breakdown']['subtotal'] == 100.0
        assert result['breakdown']['total'] == 110.5
    
    def test_multiple_items(self):
        """Test order with multiple items."""
        result = process_order(
            items=[
                {'id': '1', 'name': 'A', 'price': 50.0, 'quantity': 2},
                {'id': '2', 'name': 'B', 'price': 30.0, 'quantity': 1},
            ],
            customer={'id': 'C1', 'name': 'Jane', 'email': 'jane@test.com'}
        )
        
        assert result['success'] is True
        assert result['breakdown']['subtotal'] == 130.0
        assert result['breakdown']['total'] == 145.0
    
    def test_with_discount(self):
        """Test order with volume discount."""
        result = process_order(
            items=[
                {'id': '1', 'name': 'X', 'price': 120.0, 'quantity': 1}
            ],
            customer={'id': 'C1', 'name': 'Bob', 'email': 'bob@test.com'}
        )
        
        assert result['success'] is True
        assert result['breakdown']['discount'] == 6.0
        assert result['breakdown']['total'] == 127.14
    
    def test_premium_customer(self):
        """Test order with premium customer."""
        result = process_order(
            items=[
                {'id': '1', 'name': 'Y', 'price': 200.0, 'quantity': 1}
            ],
            customer={
                'id': 'C2', 
                'name': 'Alice', 
                'email': 'alice@test.com',
                'tier': 'premium'
            }
        )
        
        assert result['success'] is True
        assert result['breakdown']['discount'] == 20.0
        assert result['breakdown']['total'] == 198.5

