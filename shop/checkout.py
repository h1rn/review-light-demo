"""Checkout for the shop."""

TAX_RATE = 0.08


def checkout(cart):
    """Return the amount to charge for a cart."""
    subtotal = cart.total()
    tax = round(subtotal * TAX_RATE, 2)
    return round(subtotal + tax, 2)
