class Cart:
    def __init__(self):
        self.items = []
        self._discount_code = None

    def add(self, name, price, quantity=1):
        self.items.append((name, price, quantity))

    def count(self):
        return sum(quantity for _, _, quantity in self.items)

    def total(self):
        return sum(price * quantity for _, price, quantity in self.items)

    def apply_discount(self, code):
        if code not in ("SAVE10", "SAVE25"):
            raise ValueError("Unknown discount code: {!r}".format(code))
        if code == "SAVE25" and self.total() < 100:
            raise ValueError(
                "CODE SAVE25 requires a cart total of 100 or more")
        self._discount_code = code
        return self.discounted_total()

    def discounted_total(self):
        if self._discount_code == "SAVE10":
            return self.total() * 0.9
        if self._discount_code == "SAVE25" and self.total() >= 100:
            return self.total() * 0.75
        return self.total()

    def receipt(self):
        if not self.items:
            return "Total: $0.00"
        lines = []
        for name, price, quantity in self.items:
            line_total = price * quantity
            lines.append(
                "{} x{}: ${:.2f}".format(name, quantity, line_total))
        total = self.total()
        final_total = self.discounted_total()
        if final_total < total:
            discount_amount = total - final_total
            lines.append("Discount ({}): -${:.2f}".format(
                self._discount_code, discount_amount))
        lines.append("Total: ${:.2f}".format(final_total))
        return "\n".join(lines)
