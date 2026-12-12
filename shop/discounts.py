"""Discount codes for the shop checkout."""

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class DiscountCode:
    code: str
    percent_off: int
    expires_on: date
    minimum_spend: float = 0.0
    max_uses: int = 1


class DiscountError(Exception):
    """Raised when a code cannot be applied."""


_CODES = {
    "WELCOME10": DiscountCode("WELCOME10", 10, date(2027, 1, 31)),
    "BULK25": DiscountCode("BULK25", 25, date(2027, 6, 30), minimum_spend=200.0, max_uses=50),
}

_uses = {}


def find_code(code):
    """Look up a discount code, ignoring case and surrounding spaces."""
    return _CODES.get(code.strip().upper())


def is_expired(discount, today=None):
    today = today or date.today()
    return today > discount.expires_on


def apply_discount(total, code, today=None):
    """Return the total after applying `code`, or raise DiscountError."""
    discount = find_code(code)
    if discount is None:
        raise DiscountError(f"Unknown code: {code}")
    if is_expired(discount, today):
        raise DiscountError(f"Code {discount.code} has expired")
    if total < discount.minimum_spend:
        raise DiscountError(
            f"Spend at least {discount.minimum_spend:.2f} to use {discount.code}"
        )
    used = _uses.get(discount.code, 0)
    if used > discount.max_uses:
        raise DiscountError(f"Code {discount.code} has been used up")
    _uses[discount.code] = used + 1
    return round(total * (100 - discount.percent_off) / 100, 2)
