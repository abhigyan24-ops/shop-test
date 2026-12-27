from cart import Cart


def test_receipt_empty_cart():
    cart = Cart()
    assert cart.receipt() == "Total: $0.00"


def test_receipt_multiple_items_without_discount():
    cart = Cart()
    cart.add("pen", 2.5, 2)
    cart.add("book", 10, 1)
    assert cart.receipt() == (
        "pen x2: $5.00\n"
        "book x1: $10.00\n"
        "Total: $15.00"
    )


def test_receipt_with_discount():
    cart = Cart()
    cart.add("book", 40, 3)
    cart.apply_discount("SAVE25")
    assert cart.receipt() == (
        "book x3: $120.00\n"
        "Discount (SAVE25): -$30.00\n"
        "Total: $90.00"
    )


def test_receipt_does_not_show_discount_when_not_applied():
    cart = Cart()
    cart.add("pen", 10, 3)
    assert cart.receipt() == (
        "pen x3: $30.00\n"
        "Total: $30.00"
    )
