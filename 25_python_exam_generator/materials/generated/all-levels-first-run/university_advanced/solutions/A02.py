class StepIterator:
    def __init__(self, start, stop, step):
        self.current = start
        self.stop = stop
        self.step = step

    def __iter__(self):
        return self

    def __next__(self):
        if self.current >= self.stop:
            raise StopIteration
        value = self.current
        self.current = self.current + self.step
        return value

iterator = StepIterator(1, 14, 4)
result = list(iterator)
print(result)
