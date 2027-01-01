from cart import Cart
import pytest

def test_add_normal():
    cart = Cart()
    cart.add("apple", 1.5, 2)
    assert cart.count() == 2
    assert cart.total() == 3.0

def test_add_negative_price_allowed_by_implementation():
    # This verifies the current implementation's behavior.
    cart = Cart()
    cart.add("debt", -10.0, 1)
    assert cart.total() == -10.0
