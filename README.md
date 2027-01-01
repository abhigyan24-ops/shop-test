# shop-test

A small shopping cart, used to try out Orchestrator.

## Cart Usage

You can manage items and retrieve totals using the following methods:

- **`add(name, price, quantity=1)`**: Adds an item to the cart.
  `cart.add("pen", 2.5, 2)`
- **`remove_item(name, quantity=None)`**: Removes items from the cart. If `quantity` is not provided, removes all instances of the item.
  `cart.remove_item("pen", 1)`
- **`count()`**: Returns the total number of items in the cart.
  `print(cart.count())`
- **`total()`**: Returns the sum of all items without any discounts.
  `print(cart.total())`
- **`discounted_total()`**: Returns the total after applying the current discount code.
  `print(cart.discounted_total())`

## Discount Codes

You can apply discount codes using `apply_discount(code)`:

- **`SAVE10`**: Takes 10% off the cart total.
- **`SAVE25`**: Takes 25% off the cart total, but only when the cart total is 100 or more.
- Unknown codes raise a `ValueError`.

## Receipts

`cart.receipt()` returns a formatted receipt showing items, discounts, and the final total:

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
