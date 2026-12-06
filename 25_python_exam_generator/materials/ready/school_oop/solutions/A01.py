class Meter:
    def __init__(self, value):
        self.value = value
    def consume(self, amount):
        if amount <= self.value:
            self.value = self.value - amount
            return True
        return False
first = Meter(9)
second = Meter(9)
meters = [first, first, second]
print(meters[1].consume(4))
print(meters[0].consume(6))
print(meters[0].value, meters[1].value, meters[2].value)
