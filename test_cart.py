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


def test_remove_item_missing_raises():
    cart = Cart()
    cart.add("pen", 10, 3)
    try:
        cart.remove_item("apples")
    except ValueError:
        pass
    else:
        raise AssertionError("remove_item('apples') should raise ValueError")


def test_remove_item_without_quantity_removes_all():
    cart = Cart()
    cart.add("apples", 2, 3)
    cart.add("bread", 4, 1)
    cart.remove_item("apples")
    assert cart.count() == 1
    assert cart.total() == 4
    assert all(name != "apples" for name, _, _ in cart.items)


def test_remove_item_with_quantity_removes_exactly_that_many():
    cart = Cart()
    cart.add("apples", 2, 5)
    cart.add("bread", 4, 1)
    cart.remove_item("apples", 2)
    assert cart.count() == 4
    assert cart.total() == 10


def test_remove_item_across_multiple_entries():
    cart = Cart()
    cart.add("apples", 2, 2)
    cart.add("apples", 3, 2)
    cart.remove_item("apples", 3)
    assert cart.count() == 1
    assert cart.total() == 3


def test_remove_item_more_than_available_raises_without_changing_cart():
    cart = Cart()
    cart.add("apples", 2, 2)
    try:
        cart.remove_item("apples", 3)
    except ValueError:
        pass
    else:
        raise AssertionError("remove_item should raise ValueError")
    assert cart.count() == 2
    assert cart.total() == 4


def test_remove_item_invalid_quantity_raises():
    cart = Cart()
    cart.add("apples", 2, 2)
    for bad in (0, -1, 1.5, True):
        try:
            cart.remove_item("apples", bad)
        except ValueError:
            pass
        else:
            raise AssertionError(
                "remove_item(quantity={!r}) should raise ValueError".format(bad))
    assert cart.count() == 2


def test_remove_item_updates_total_with_save10():
    cart = Cart()
    cart.add("apples", 10, 4)
    cart.apply_discount("SAVE10")
    cart.remove_item("apples", 1)
    assert cart.total() == 30
    assert cart.discounted_total() == 27.0


def test_remove_item_updates_discounted_total_with_save25():
    cart = Cart()
    cart.add("apples", 25, 5)  # total 125
    cart.apply_discount("SAVE25")
    cart.remove_item("apples", 1)  # total 100
    assert cart.total() == 100
    assert cart.discounted_total() == 75.0
    cart.remove_item("apples", 1)  # total 75, below SAVE25 threshold
    assert cart.total() == 75
    assert cart.discounted_total() == 75
