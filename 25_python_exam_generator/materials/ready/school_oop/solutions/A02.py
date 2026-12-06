class ReadingWindow:
    def __init__(self, capacity):
        self.capacity = capacity
        self.values = []
    def add(self, value):
        self.values.append(value)
        if len(self.values) > self.capacity:
            self.values.pop(0)
    def average(self):
        if len(self.values) == 0:
            return None
        total = 0
        for value in self.values:
            total = total + value
        return total / len(self.values)
    def snapshot(self):
        return self.values[:]
