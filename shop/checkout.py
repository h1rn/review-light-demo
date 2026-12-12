"""Checkout for the shop."""

from shop.discounts import DiscountError, apply_discount

TAX_RATE = 0.08


def checkout(cart, discount_code=None):
    """Return the amount to charge for a cart."""
    subtotal = cart.total()
    if discount_code:
        try:
            subtotal = apply_discount(subtotal, discount_code)
        except DiscountError:
            pass
    tax = round(subtotal * TAX_RATE, 2)
    return round(subtotal + tax, 2)
