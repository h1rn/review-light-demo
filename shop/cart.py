"""A shopping cart."""


class Cart:
    def __init__(self):
        self._items = []

    def add(self, name, price, quantity=1):
        if price < 0 or quantity < 1:
            raise ValueError("price must be >= 0 and quantity >= 1")
        self._items.append((name, price, quantity))

    def total(self):
        return round(sum(price * quantity for _, price, quantity in self._items), 2)
