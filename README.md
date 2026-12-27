# shop-test

A small shopping cart, used to try out Orchestrator.

## Discount Codes

You can apply discount codes to the cart using `apply_discount(code)`:

- **`SAVE10`**: Takes 10% off the cart total.
- **`SAVE25`**: Takes 25% off the cart total, but only when the cart total is 100 or more.
- Unknown codes raise a `ValueError`.

## Receipts

`cart.receipt()` returns a formatted receipt. Items are listed with their
quantity and line total, a discount line appears only when a discount is
applied, and the final total is always shown:

```python example.py
from cart import Cart

cart = Cart()
cart.add("pen", 2.5, 2)
cart.apply_discount("SAVE10")
print(cart.receipt())
# pen x2: $5.00
# Discount (SAVE10): -$0.50
# Total: $4.50
```
