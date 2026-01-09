# Order validation

from typing import List, Tuple
from .models import OrderContext, Item, Customer


class ValidationError(Exception):
    """Validation error."""
    pass


def validate_item(item: Item) -> List[str]:
    """Validate a single item."""
    errors = []
    
    if not item.id:
        errors.append(f"Item missing ID")
    if not item.name:
        errors.append(f"Item {item.id} missing name")
    if item.price < 0:
        errors.append(f"Item {item.id} has negative price")
    if item.quantity < 1:
        errors.append(f"Item {item.id} has invalid quantity")
    
    return errors


def validate_items(items: List[Item]) -> List[str]:
    """Validate all items."""
    if not items:
        return ["Order must contain at least one item"]
    
    errors = []
    for item in items:
        errors.extend(validate_item(item))
    
    return errors


def validate_customer(customer: Customer) -> List[str]:
    """Validate customer."""
    errors = []
    
    if not customer.id:
        errors.append("Customer missing ID")
    if not customer.email:
        errors.append("Customer missing email")
    elif '@' not in customer.email:
        errors.append("Customer email is invalid")
    
    return errors


def validate_order(context: OrderContext) -> Tuple[bool, List[str]]:
    """Validate entire order."""
    errors = []
    
    errors.extend(validate_items(context.items))
    errors.extend(validate_customer(context.customer))
    
    # Check minimum order value
    subtotal = sum(item.subtotal() for item in context.items)
    if subtotal < 1.0:
        errors.append("Minimum order value is $1.00")
    
    # Check maximum items
    total_quantity = sum(item.quantity for item in context.items)
    if total_quantity > 100:
        errors.append("Maximum 100 items per order")
    
    return (len(errors) == 0, errors)

