seats = [[0, 1, 0, 0, 1], [1, 0, 0, 0, 0], [0, 0, 0, 1, 0]]
group_size = 3
selected_row = -1
selected_column = -1
row = 0
while row < len(seats) and selected_row == -1:
    run = 0
    column = 0
    while column < len(seats[row]) and selected_row == -1:
        if seats[row][column] == 0:
            run = run + 1
        else:
            run = 0
        if run == group_size:
            selected_row = row
            selected_column = column - group_size + 1
        column = column + 1
    row = row + 1
if selected_row != -1:
    for column in range(selected_column, selected_column + group_size):
        seats[selected_row][column] = 1
print(selected_row, selected_column)
print(seats)
