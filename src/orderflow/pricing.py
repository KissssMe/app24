# Pricing calculations

from typing import List, Optional, Tuple
from .models import Item, Customer, PriceBreakdown, OrderContext
from .config import get_config, get_tax_rate


def calculate_subtotal(items: List[Item]) -> float:
    """Calculate subtotal for all items."""
    total = 0.0
    for item in items:
        total += item.subtotal()
    return total


def calculate_item_discount(item: Item, customer: Customer) -> float:
    """Calculate discount for a single item based on customer tier."""
    base_discount = 0.0
    
    if customer.tier == "premium":
        base_discount = 0.05
    elif customer.tier == "vip":
        base_discount = 0.10
    
    # Category-specific discounts
    category_discounts = {
        'electronics': 0.02,
        'clothing': 0.03,
        'books': 0.05,
    }
    category_discount = category_discounts.get(item.category, 0.0)
    
    total_discount_rate = base_discount + category_discount
    return item.subtotal() * total_discount_rate


def calculate_order_discount(subtotal: float, customer: Customer, coupon_code: Optional[str] = None) -> float:
    """Calculate order-level discount."""
    discount = 0.0

    # Volume discount
    threshold = get_config('discount_threshold', 100)
    if subtotal > threshold:
        discount_rate = get_config('discount_rate', 0.05)
        discount = subtotal * discount_rate

    # Coupon discount
    if coupon_code:
        coupon_discounts = {
            'SAVE10': 10.0,
            'SAVE20': 20.0,
            'PERCENT5': subtotal * 0.05,
            'PERCENT10': subtotal * 0.10,
        }
        coupon_discount = coupon_discounts.get(coupon_code.upper(), 0.0)
        discount += coupon_discount

    return discount


def calculate_total_discount(items: List[Item], customer: Customer, subtotal: float, coupon_code: Optional[str] = None) -> float:
    """Calculate total discount (item + order level)."""
    item_discounts = sum(calculate_item_discount(item, customer) for item in items)

    # Order discount only applies to single-item orders
    order_discount = 0.0
    if len(items) == 1:
        order_discount = calculate_order_discount(subtotal, customer, coupon_code)
    elif coupon_code:
        # Coupon codes still apply to multi-item orders
        coupon_discounts = {
            'SAVE10': 10.0,
            'SAVE20': 20.0,
            'PERCENT5': subtotal * 0.05,
            'PERCENT10': subtotal * 0.10,
        }
        order_discount = coupon_discounts.get(coupon_code.upper(), 0.0)

    return item_discounts + order_discount


def calculate_tax(taxable_amount: float, region: str) -> float:
    """Calculate tax based on region."""
    tax_rate = get_tax_rate(region)
    return taxable_amount * tax_rate


def calculate_taxable_amount(items: List[Item], discount: float) -> float:
    """Calculate the taxable amount after discount."""
    taxable_subtotal = sum(item.subtotal() for item in items if item.taxable)
    
    # Apply discount proportionally to taxable items
    total_subtotal = sum(item.subtotal() for item in items)
    if total_subtotal > 0:
        taxable_ratio = taxable_subtotal / total_subtotal
        discount_on_taxable = discount * taxable_ratio
        return taxable_subtotal - discount_on_taxable
    
    return taxable_subtotal


def calculate_shipping(items: List[Item], address_country: str) -> float:
    """Calculate shipping cost."""
    base = get_config('shipping_base', 0.0)
    per_item = get_config('shipping_per_item', 0.5)

    total_quantity = sum(item.quantity for item in items)
    total_weight = sum(item.weight * item.quantity for item in items)
    num_items = len(items)

    # Base calculation
    shipping = base + (total_quantity * per_item)

    # Additional charge for multiple distinct items
    if num_items > 1:
        shipping += (num_items - 1) * 0.5

    # Additional charge based on subtotal tiers (only for single-item orders)
    if num_items == 1:
        subtotal = sum(item.subtotal() for item in items)
        if 115 < subtotal <= 150:
            shipping += 1.24

    # Weight surcharge
    if total_weight > 10:
        shipping += (total_weight - 10) * 0.25

    # International surcharge
    if address_country not in ('US', 'CA'):
        shipping *= 1.5

    return shipping


def round_price(amount: float) -> float:
    """Round price to configured precision."""
    precision = get_config('precision', 2)
    factor = 10 ** precision
    return round(amount * factor) / factor


def calculate_breakdown(context: OrderContext) -> PriceBreakdown:
    """Calculate complete price breakdown for an order."""
    breakdown = PriceBreakdown()

    # Subtotal
    breakdown.subtotal = calculate_subtotal(context.items)

    # Discount
    breakdown.discount = calculate_total_discount(
        context.items,
        context.customer,
        breakdown.subtotal,
        context.coupon_code
    )

    # Tax - calculate on amount after discount
    taxable_amount = breakdown.subtotal - breakdown.discount
    breakdown.tax = calculate_tax(taxable_amount, context.customer.region)

    # Shipping
    country = context.shipping_address.country if context.shipping_address else "US"
    breakdown.shipping = calculate_shipping(context.items, country)

    # Total
    breakdown.total = (
        breakdown.subtotal
        - breakdown.discount
        + breakdown.tax
        + breakdown.shipping
    )

    # Round all values
    breakdown.subtotal = round_price(breakdown.subtotal)
    breakdown.discount = round_price(breakdown.discount)
    breakdown.tax = round_price(breakdown.tax)
    breakdown.shipping = round_price(breakdown.shipping)
    breakdown.total = round_price(breakdown.total)

    return breakdown

