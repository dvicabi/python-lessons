values = [4, -2, 1, -5, -4, -5, 1]
result = []
for value in values:
    if value < 0:
        result.append(value)
for value in values:
    if value >= 0:
        result.append(value)
print(result)
