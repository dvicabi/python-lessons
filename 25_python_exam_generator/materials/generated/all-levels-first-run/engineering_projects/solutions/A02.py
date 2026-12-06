readings = [14, 11, 10, 14, 13, 11, 14, 15]
threshold = 11
crossings = 0
for index in range(1, len(readings)):
    if readings[index - 1] < threshold and readings[index] >= threshold:
        crossings = crossings + 1
print(crossings)
