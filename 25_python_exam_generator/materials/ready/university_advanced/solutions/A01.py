class Base:
    def transform(self, value, trail):
        trail.append("base:" + str(value))
        return value

class Add(Base):
    def transform(self, value, trail):
        trail.append("add:" + str(value))
        result = super().transform(value + 3, trail)
        trail.append("add-done")
        return result

class Double(Base):
    def transform(self, value, trail):
        trail.append("double:" + str(value))
        result = super().transform(value * 2, trail)
        trail.append("double-done")
        return result

class AddThenDouble(Add, Double):
    pass

class DoubleThenAdd(Double, Add):
    pass

first = []
second = []
print(AddThenDouble().transform(5, first))
print(first)
print(DoubleThenAdd().transform(5, second))
print(second)
