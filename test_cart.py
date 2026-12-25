from cart import Cart


def test_count_empty_cart():
    cart = Cart()
    assert cart.count() == 0


def test_count_items():
    cart = Cart()
    cart.add("pen", 10, 3)
    cart.add("book", 20, 2)
    assert cart.count() == 5


def test_total():
    cart = Cart()
    cart.add("pen", 10, 3)
    assert cart.total() == 30


def test_add_unaffected_by_discount():
    cart = Cart()
    cart.add("pen", 10, 3)
    cart.add("book", 40, 2)
    assert cart.total() == 110


def test_save10_reduces_total_by_ten_percent():
    cart = Cart()
    cart.add("pen", 10, 3)
    assert cart.apply_discount("SAVE10") == 27.0
    assert cart.total() == 30  # total() unchanged


def test_save25_reduces_total_by_25_percent_when_at_least_100():
    cart = Cart()
    cart.add("book", 40, 3)  # total 120
    assert cart.apply_discount("SAVE25") == 90.0
    assert cart.total() == 120  # total() unchanged


def test_save25_exactly_at_100_qualifies():
    cart = Cart()
    cart.add("device", 100, 1)
    assert cart.apply_discount("SAVE25") == 75.0


def test_save25_raises_under_100():
    cart = Cart()
    cart.add("pen", 10, 3)  # total 30
    try:
        cart.apply_discount("SAVE25")
    except ValueError:
        pass
    else:
        raise AssertionError("apply_discount('SAVE25') should raise ValueError")


def test_unknown_code_raises():
    cart = Cart()
    cart.add("pen", 10, 3)
    for bad in ("SALE", "SAVE90", ""):
        try:
            cart.apply_discount(bad)
        except ValueError:
            pass
        else:
            raise AssertionError(
                "apply_discount({!r}) should raise ValueError".format(bad))
