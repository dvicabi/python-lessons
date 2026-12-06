class RouteCard:
    def __init__(self, balance):
        self.balance = balance
    def cost(self, stops):
        return 2 * stops
    def ride(self, stops):
        if stops <= 0:
            return False
        price = self.cost(stops)
        if price > self.balance:
            return False
        self.balance = self.balance - price
        return True
class CappedCard(RouteCard):
    def cost(self, stops):
        price = super().cost(stops)
        if price > 6:
            price = 6
        return price
