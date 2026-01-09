# Public API

from typing import Dict, Any, List, Optional
from .models import Item, Customer, Address, OrderContext, PaymentMethod
from .processor import get_processor, reset_processor
from .config import set_config, get_config


def process_order(
    items: List[Dict[str, Any]],
    customer: Dict[str, Any],
    shipping_address: Optional[Dict[str, Any]] = None,
    payment_method: str = "credit_card",
    coupon_code: Optional[str] = None,
    **kwargs
) -> Dict[str, Any]:
    """
    Process an order and return the result.
    
    Args:
        items: List of item dicts with keys: id, name, price, quantity, category, taxable
        customer: Customer dict with keys: id, name, email, region, tier
        shipping_address: Optional address dict
        payment_method: Payment method string
        coupon_code: Optional coupon code
        **kwargs: Additional metadata
        
    Returns:
        Dict with order result including breakdown
    """
    # Convert items
    order_items = []
    for item_data in items:
        order_items.append(Item(
            id=item_data.get('id', ''),
            name=item_data.get('name', ''),
            price=float(item_data.get('price', 0)),
            quantity=int(item_data.get('quantity', 1)),
            category=item_data.get('category', 'general'),
            taxable=item_data.get('taxable', True),
            weight=float(item_data.get('weight', 0)),
        ))
    
    # Convert customer
    order_customer = Customer(
        id=customer.get('id', ''),
        name=customer.get('name', ''),
        email=customer.get('email', ''),
        region=customer.get('region', 'default'),
        tier=customer.get('tier', 'standard'),
    )
    
    # Convert address
    order_address = None
    if shipping_address:
        order_address = Address(
            street=shipping_address.get('street', ''),
            city=shipping_address.get('city', ''),
            state=shipping_address.get('state', ''),
            zip_code=shipping_address.get('zip_code', ''),
            country=shipping_address.get('country', 'US'),
        )
    
    # Convert payment method
    payment_methods = {
        'credit_card': PaymentMethod.CREDIT_CARD,
        'debit_card': PaymentMethod.DEBIT_CARD,
        'paypal': PaymentMethod.PAYPAL,
        'bank_transfer': PaymentMethod.BANK_TRANSFER,
    }
    pm = payment_methods.get(payment_method, PaymentMethod.CREDIT_CARD)
    
    # Create context
    context = OrderContext(
        items=order_items,
        customer=order_customer,
        shipping_address=order_address,
        payment_method=pm,
        coupon_code=coupon_code,
        metadata=kwargs,
    )
    
    # Process
    processor = get_processor()
    result = processor.process(context)
    
    # Convert to dict
    return {
        'order_id': result.order_id,
        'status': result.status.value,
        'breakdown': result.breakdown.to_dict(),
        'errors': result.errors,
        'warnings': result.warnings,
        'success': result.is_successful(),
    }


def get_order_summary(result: Dict[str, Any]) -> str:
    """Get a human-readable order summary."""
    if not result.get('success'):
        return f"Order failed: {', '.join(result.get('errors', []))}"
    
    breakdown = result.get('breakdown', {})
    lines = [
        f"Order {result.get('order_id')}",
        f"  Subtotal: ${breakdown.get('subtotal', 0):.2f}",
        f"  Discount: -${breakdown.get('discount', 0):.2f}",
        f"  Tax: ${breakdown.get('tax', 0):.2f}",
        f"  Shipping: ${breakdown.get('shipping', 0):.2f}",
        f"  Total: ${breakdown.get('total', 0):.2f}",
    ]
    
    if result.get('warnings'):
        lines.append(f"  Warnings: {', '.join(result['warnings'])}")
    
    return '\n'.join(lines)


def configure(key: str, value: Any) -> None:
    """Set a configuration value."""
    set_config(key, value)


def reset() -> None:
    """Reset all state."""
    reset_processor()

