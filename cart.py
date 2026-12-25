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
