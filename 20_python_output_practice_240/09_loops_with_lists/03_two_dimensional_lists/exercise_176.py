# תרגיל 176 | תנאי מקונן בשלוש רמות
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, buffer, rounds.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 8
buffer = 6
rounds = 0
matrix = [[1, 6, 2], [5, 2, 8], [9, 7, 5]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
        if (v + total) % 3 != 0:
            total += v
            if total > buffer:
                if total % 2 == 0:
                    rounds += 2
                else:
                    buffer += 1
        else:
            total -= 2
        if total - buffer > rounds:
            total -= rounds
            buffer += 1
        else:
            rounds += 1
        if total >= buffer:
            matrix[i][j] = v + rounds % 3
        else:
            matrix[i][j] = v - 1
    print(i, total, buffer, rounds)
print("FINAL", total, buffer, rounds)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 2 6 3
# 1 13 8 6
# 2 17 10 10
# FINAL 17 10 10
# MATRIX [[2, 5, 1], [6, 1, 8], [11, 7, 6]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=17, buffer=10, rounds=10, matrix=[[2, 5, 1], [6, 1, 8], [11, 7, 6]]
