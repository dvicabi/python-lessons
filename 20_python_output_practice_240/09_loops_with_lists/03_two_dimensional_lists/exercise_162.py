# תרגיל 162 | העברה בין שני מונים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים left, right, moves.
# רשמו גם את הערכים שלהם בסיום התוכנית.

left = 8
right = 6
moves = 1
matrix = [[9, 5, 1], [4, 1, 7], [8, 6, 4]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
        if left < right:
            left += v
            if left % 3 == 0:
                right -= 2
        else:
            right += v
        if left - right >= 2:
            moves += 1
            left -= 1
        elif left == right:
            moves += 2
        else:
            moves -= 1
        if left >= right:
            matrix[i][j] = v + moves % 3
        else:
            matrix[i][j] = v - 1
    print(i, left, right, moves)
print("FINAL", left, right, moves)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 14 15 -2
# 1 16 21 -1
# 2 26 23 0
# FINAL 26 23 0
# MATRIX [[8, 4, 0], [6, 1, 6], [8, 5, 4]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: left=26, right=23, moves=0, matrix=[[8, 4, 0], [6, 1, 6], [8, 5, 4]]
