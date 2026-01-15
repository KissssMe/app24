# Pricing engine

class PricingEngine:
    """Main pricing calculation engine."""
    
    def __init__(self, data_source):
        self._source = data_source
    
    def compute(self, product_id, base):
        """Compute price."""
        mult = self._source.get(product_id, 1.0)
        return base * mult



