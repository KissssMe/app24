# Data models for order processing

from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any
from enum import Enum
from datetime import datetime


class OrderStatus(Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    FAILED = "failed"


class PaymentMethod(Enum):
    CREDIT_CARD = "credit_card"
    DEBIT_CARD = "debit_card"
    PAYPAL = "paypal"
    BANK_TRANSFER = "bank_transfer"


@dataclass
class Item:
    """A single item in an order."""
    id: str
    name: str
    price: float
    quantity: int = 1
    category: str = "general"
    taxable: bool = True
    weight: float = 0.0
    
    def subtotal(self) -> float:
        return self.price * self.quantity


@dataclass
class Customer:
    """Customer information."""
    id: str
    name: str
    email: str
    region: str = "default"
    tier: str = "standard"  # standard, premium, vip
    
    
@dataclass
class Address:
    """Shipping address."""
    street: str
    city: str
    state: str
    zip_code: str
    country: str = "US"


@dataclass
class OrderContext:
    """Context for order processing."""
    items: List[Item]
    customer: Customer
    shipping_address: Optional[Address] = None
    payment_method: PaymentMethod = PaymentMethod.CREDIT_CARD
    coupon_code: Optional[str] = None
    notes: str = ""
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class PriceBreakdown:
    """Breakdown of order pricing."""
    subtotal: float = 0.0
    discount: float = 0.0
    tax: float = 0.0
    shipping: float = 0.0
    total: float = 0.0
    
    def to_dict(self) -> Dict[str, float]:
        return {
            'subtotal': self.subtotal,
            'discount': self.discount,
            'tax': self.tax,
            'shipping': self.shipping,
            'total': self.total,
        }


@dataclass
class OrderResult:
    """Result of order processing."""
    order_id: str
    status: OrderStatus
    breakdown: PriceBreakdown
    errors: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    processed_at: Optional[datetime] = None
    
    def is_successful(self) -> bool:
        return self.status == OrderStatus.COMPLETED and not self.errors

