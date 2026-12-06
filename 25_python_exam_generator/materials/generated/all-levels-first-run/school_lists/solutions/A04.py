readings = [14, 15, 10, 15, 18, 18, 16, 12]
threshold = 14
crossings = 0
for index in range(1, len(readings)):
    if readings[index - 1] < threshold and readings[index] >= threshold:
        crossings = crossings + 1
print(crossings)
