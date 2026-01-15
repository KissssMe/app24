# Calculation helpers

def apply_tax(amount, rate=0.08):
    """Apply tax to amount."""
    return amount * (1 + rate)


def apply_discount(amount, discount):
    """Apply discount to amount."""
    return amount * (1 - discount)



