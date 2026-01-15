# Tax calculator implementation


def calculate_tax(amount: float, category: str) -> float:
    """
    Calculate tax for a product.

    Args:
        amount: Product price in dollars
        category: Product category

    Returns:
        float: Tax amount in dollars
    """
    return amount * 0.05


def calculate_total(amount: float, category: str) -> float:
    """
    Calculate total price including tax.

    Args:
        amount: Product price in dollars
        category: Product category

    Returns:
        float: Total price including tax
    """
    tax = calculate_tax(amount, category)
    return amount + tax
