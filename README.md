# shop-test

A small shopping cart, used to try out Orchestrator.

## Discount Codes

You can apply discount codes to the cart using `apply_discount(code)`:

- **`SAVE10`**: Takes 10% off the cart total.
- **`SAVE25`**: Takes 25% off the cart total, but only when the cart total is 100 or more.
- Unknown codes raise a `ValueError`.
