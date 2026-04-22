def validate_order_input(order_type: str, quantity: float, price: float = None):
    """Validates basic order parameters before API execution."""
    if quantity <= 0:
        raise ValueError("Quantity must be strictly positive.")
        
    if order_type == 'LIMIT':
        if price is None:
            raise ValueError("Price must be specified for LIMIT orders.")
        if price <= 0:
            raise ValueError("Price must be strictly positive for LIMIT orders.")