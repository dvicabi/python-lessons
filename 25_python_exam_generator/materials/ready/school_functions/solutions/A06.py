def spread(board):
    result = []
    rows = len(board)
    for row in range(rows):
        new_row = []
        for column in range(len(board[row])):
            value = board[row][column]
            if row > 0 and board[row - 1][column] == 1:
                value = 1
            if row + 1 < rows and board[row + 1][column] == 1:
                value = 1
            if column > 0 and board[row][column - 1] == 1:
                value = 1
            if column + 1 < len(board[row]) and board[row][column + 1] == 1:
                value = 1
            new_row.append(value)
        result.append(new_row)
    return result
