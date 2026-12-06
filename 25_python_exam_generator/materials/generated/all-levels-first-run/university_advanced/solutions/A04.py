class Stock:
    def __init__(self, quantity):
        self.quantity = quantity

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, value):
        if value < 0:
            raise ValueError("quantity must be nonnegative")
        self._quantity = value

stock = Stock(2)
stock.quantity = 15
print(stock.quantity)
