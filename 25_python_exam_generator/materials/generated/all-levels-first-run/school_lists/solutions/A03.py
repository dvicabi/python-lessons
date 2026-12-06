matrix = [[-2, 8, 3, 0], [9, 4, -2, 4], [8, 3, 6, 5]]
spreads = []
for row in matrix:
    lowest = row[0]
    highest = row[0]
    for value in row:
        if value < lowest:
            lowest = value
        if value > highest:
            highest = value
    spreads.append(highest - lowest)
print(spreads)
