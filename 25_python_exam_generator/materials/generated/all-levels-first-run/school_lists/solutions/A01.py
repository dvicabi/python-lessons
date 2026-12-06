size = 5
signal = 0
for row in range(1, size + 1):
    for column in range(1, row + 1):
        if (row + column) % 2 == 0:
            signal = signal + row - column
print(signal)
