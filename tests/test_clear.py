from cart import Cart


def test_clear_removes_all_items():
    cart = Cart()
    cart.add("pen", 10, 3)
    cart.add("book", 20, 1)
    assert cart.clear() is None
    assert cart.items == []
    assert cart.count() == 0
    assert cart.total() == 0
    assert cart.is_empty() is True
    assert cart.receipt() == "Total: $0.00"


def test_clear_on_empty_cart_works():
    cart = Cart()
    cart.clear()
    assert cart.items == []
    assert cart.count() == 0
    assert cart.total() == 0
    assert cart.is_empty() is True


def test_clear_can_be_called_twice():
    cart = Cart()
    cart.add("pen", 5, 2)
    cart.clear()
    cart.clear()
    assert cart.count() == 0
    assert cart.total() == 0
    assert cart.discounted_total() == 0


def test_clear_removes_discount_too():
    cart = Cart()
    cart.add("book", 40, 3)          # total 120
    cart.apply_discount("SAVE25")
    assert cart.discounted_total() == 90.0
    cart.clear()
    assert cart.total() == 0
    assert cart.discounted_total() == 0
    assert cart.receipt() == "Total: $0.00"


def test_cart_can_be_used_again_after_clear():
    cart = Cart()
    cart.add("pen", 10, 3)
    cart.apply_discount("SAVE10")
    cart.clear()
    cart.add("book", 20, 2)
    assert cart.count() == 2
    assert cart.total() == 40
    assert cart.discounted_total() == 40   # the cleared discount is not reused
