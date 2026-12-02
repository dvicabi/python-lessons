# תרגיל 196 | תנאי מקונן בשלוש רמות
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, buffer, rounds.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 3
buffer = 7
rounds = 0
matrix = [[2, 7, 3], [6, 3, 9], [1, 8, 6]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 4):
            v = matrix[i][j] + k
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
            if (total + buffer) % 2 == 0:
                matrix[i][j] += 1
            else:
                matrix[i][j] -= 1
    print(i, total, buffer, rounds)
print("FINAL", total, buffer, rounds)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 17 9 9
# 1 -1 9 18
# 2 31 13 32
# FINAL 31 13 32
# MATRIX [[5, 10, 4], [9, 6, 12], [2, 9, 7]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=31, buffer=13, rounds=32, matrix=[[5, 10, 4], [9, 6, 12], [2, 9, 7]]
