board = [[0, 5, 0], [2, 0, 7], [0, 3, 8], [4, 0, 0]]
rows = len(board)
columns = len(board[0])
for column in range(columns):
    write_row = rows - 1
    for row in range(rows - 1, -1, -1):
        if board[row][column] != 0:
            value = board[row][column]
            board[row][column] = 0
            board[write_row][column] = value
            write_row = write_row - 1
print(board)
