numbers = [[2, 4, 6, 8], [1, 100, 200, 3], [5, 7, 9, 11]]
rows = len(numbers)
columns = len(numbers[0])
total = 0
for row in range(rows):
    for column in range(columns):
        if row == 0 or row == rows - 1 or column == 0 or column == columns - 1:
            total = total + numbers[row][column]
print(total)
