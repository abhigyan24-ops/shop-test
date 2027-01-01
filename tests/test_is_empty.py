from cart import Cart

def test_is_empty():
    cart = Cart()
    assert cart.is_empty() is True
    
    cart.add("pen", 1.0, 1)
    assert cart.is_empty() is False
    
    cart.remove_item("pen")
    assert cart.is_empty() is True
