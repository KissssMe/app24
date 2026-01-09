# Order processor

from typing import Optional
from datetime import datetime
import uuid

from .models import OrderContext, OrderResult, OrderStatus, PriceBreakdown
from .pricing import calculate_breakdown
from .validators import validate_order
from .config import get_config, reset_config


class OrderProcessor:
    """Main order processor."""
    
    def __init__(self):
        self._processed_count = 0
    
    def process(self, context: OrderContext) -> OrderResult:
        """Process an order."""
        order_id = self._generate_order_id()
        
        # Validate
        is_valid, errors = validate_order(context)
        if not is_valid:
            return OrderResult(
                order_id=order_id,
                status=OrderStatus.FAILED,
                breakdown=PriceBreakdown(),
                errors=errors
            )
        
        # Calculate pricing
        try:
            breakdown = calculate_breakdown(context)
        except Exception as e:
            return OrderResult(
                order_id=order_id,
                status=OrderStatus.FAILED,
                breakdown=PriceBreakdown(),
                errors=[f"Pricing calculation failed: {str(e)}"]
            )
        
        # Check for warnings
        warnings = self._check_warnings(context, breakdown)
        
        self._processed_count += 1
        
        return OrderResult(
            order_id=order_id,
            status=OrderStatus.COMPLETED,
            breakdown=breakdown,
            warnings=warnings,
            processed_at=datetime.now()
        )
    
    def _generate_order_id(self) -> str:
        """Generate unique order ID."""
        return f"ORD-{uuid.uuid4().hex[:8].upper()}"
    
    def _check_warnings(self, context: OrderContext, breakdown: PriceBreakdown) -> list:
        """Check for warnings."""
        warnings = []
        
        if breakdown.total > 1000:
            warnings.append("Large order - manual review recommended")
        
        if breakdown.discount > breakdown.subtotal * 0.3:
            warnings.append("High discount rate applied")
        
        return warnings
    
    @property
    def processed_count(self) -> int:
        return self._processed_count


# Global processor instance
_processor: Optional[OrderProcessor] = None


def get_processor() -> OrderProcessor:
    """Get or create processor instance."""
    global _processor
    if _processor is None:
        _processor = OrderProcessor()
    return _processor


def reset_processor() -> None:
    """Reset processor."""
    global _processor
    _processor = None
    reset_config()

