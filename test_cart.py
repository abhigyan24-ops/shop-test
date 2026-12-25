from cart import Cart


def test_total():
    cart = Cart()
    cart.add("pen", 10, 3)
    assert cart.total() == 30
