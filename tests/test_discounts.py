from datetime import date

import pytest

from shop.discounts import DiscountError, apply_discount, find_code, is_expired


def test_find_code_ignores_case_and_spaces():
    assert find_code("  welcome10 ").code == "WELCOME10"


def test_unknown_code_is_rejected():
    with pytest.raises(DiscountError):
        apply_discount(50.0, "NOPE")


def test_percentage_is_taken_off_the_total():
    assert apply_discount(80.0, "WELCOME10", today=date(2026, 12, 1)) == 72.0


def test_expired_code_is_rejected():
    assert is_expired(find_code("WELCOME10"), today=date(2027, 2, 1))
    with pytest.raises(DiscountError):
        apply_discount(80.0, "WELCOME10", today=date(2027, 2, 1))


def test_minimum_spend_is_enforced():
    with pytest.raises(DiscountError):
        apply_discount(150.0, "BULK25", today=date(2026, 12, 1))
