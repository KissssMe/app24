# Discount engine

from typing import Dict, List, Optional, Callable
from dataclasses import dataclass
from .models import Item, Customer, OrderContext


@dataclass
class DiscountRule:
    """A discount rule."""
    id: str
    name: str
    priority: int
    condition: Callable[[OrderContext], bool]
    calculator: Callable[[OrderContext, float], float]
    stackable: bool = True


# Discount rule registry
_rules: Dict[str, DiscountRule] = {}


def register_rule(rule: DiscountRule) -> None:
    """Register a discount rule."""
    _rules[rule.id] = rule


def get_rule(rule_id: str) -> Optional[DiscountRule]:
    """Get a discount rule by ID."""
    return _rules.get(rule_id)


def get_all_rules() -> List[DiscountRule]:
    """Get all registered rules."""
    return sorted(_rules.values(), key=lambda r: r.priority)


def clear_rules() -> None:
    """Clear all rules."""
    _rules.clear()


def apply_rules(context: OrderContext, subtotal: float) -> float:
    """Apply all applicable discount rules."""
    total_discount = 0.0
    applied_non_stackable = False
    
    for rule in get_all_rules():
        if not rule.condition(context):
            continue
        
        if not rule.stackable and applied_non_stackable:
            continue
        
        discount = rule.calculator(context, subtotal)
        total_discount += discount
        
        if not rule.stackable:
            applied_non_stackable = True
    
    return total_discount


# Built-in rules
def _first_order_condition(ctx: OrderContext) -> bool:
    return ctx.metadata.get('is_first_order', False)

def _first_order_calculator(ctx: OrderContext, subtotal: float) -> float:
    return subtotal * 0.15

def _bulk_condition(ctx: OrderContext) -> bool:
    total_qty = sum(item.quantity for item in ctx.items)
    return total_qty >= 10

def _bulk_calculator(ctx: OrderContext, subtotal: float) -> float:
    total_qty = sum(item.quantity for item in ctx.items)
    if total_qty >= 50:
        return subtotal * 0.10
    elif total_qty >= 20:
        return subtotal * 0.07
    else:
        return subtotal * 0.03


# Register built-in rules
register_rule(DiscountRule(
    id='first_order',
    name='First Order Discount',
    priority=1,
    condition=_first_order_condition,
    calculator=_first_order_calculator,
    stackable=False
))

register_rule(DiscountRule(
    id='bulk',
    name='Bulk Order Discount',
    priority=2,
    condition=_bulk_condition,
    calculator=_bulk_calculator,
    stackable=True
))

