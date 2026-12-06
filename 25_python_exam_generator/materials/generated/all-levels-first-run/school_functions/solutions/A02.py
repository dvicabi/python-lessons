def revise(values):
    values.append(10)
    values = [0]
    return values

original = [6]
returned = revise(original)
print(original)
print(returned)
