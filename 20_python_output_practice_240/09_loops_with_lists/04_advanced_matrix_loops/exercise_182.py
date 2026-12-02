# תרגיל 182 | העברה בין שני מונים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים left, right, moves.
# רשמו גם את הערכים שלהם בסיום התוכנית.

left = 3
right = 7
moves = 1
matrix = [[1, 6, 2], [5, 2, 8], [9, 7, 5]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 4):
            v = matrix[i][j] + k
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
            if (left + right) % 2 == 0:
                matrix[i][j] += 1
            else:
                matrix[i][j] -= 1
    print(i, left, right, moves)
print("FINAL", left, right, moves)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 26 21 1
# 1 54 47 0
# 2 84 89 -1
# FINAL 84 89 -1
# MATRIX [[0, 5, 1], [6, 1, 7], [10, 6, 4]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: left=84, right=89, moves=-1, matrix=[[0, 5, 1], [6, 1, 7], [10, 6, 4]]
