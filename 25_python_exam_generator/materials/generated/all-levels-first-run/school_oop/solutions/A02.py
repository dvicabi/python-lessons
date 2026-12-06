class ProcessingPlan:
    def __init__(self, unit_price):
        self.unit_price = unit_price

    def price(self, units):
        return self.unit_price * units

class DiscountPlan(ProcessingPlan):
    def __init__(self, unit_price, discount):
        super().__init__(unit_price)
        self.discount = discount

    def price(self, units):
        return super().price(units) - self.discount

plan = DiscountPlan(14, 4)
result = plan.price(3)
print(result)
