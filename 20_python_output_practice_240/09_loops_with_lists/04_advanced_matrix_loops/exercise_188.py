# תרגיל 188 | תלות במיקום ובערך
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, weight, flags.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 2
weight = 7
flags = 1
matrix = [[4, 9, 5], [8, 5, 2], [3, 1, 8]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 4):
            v = matrix[i][j] + k
            t = k - 1
            if t % 2 == 0:
                total += v * weight
                if total % 3 == 0:
                    flags += 1
            else:
                total -= v
            if flags > 1 and v < 6:
                weight += 2
            elif total % 2 != 0:
                weight -= 1
            if (total + weight) % 2 == 0:
                matrix[i][j] += 1
            else:
                matrix[i][j] -= 1
    print(i, total, weight, flags)
print("FINAL", total, weight, flags)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 294 6 2
# 1 511 11 7
# 2 987 12 12
# FINAL 987 12 12
# MATRIX [[5, 12, 8], [9, 2, 3], [4, 2, 7]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=987, weight=12, flags=12, matrix=[[5, 12, 8], [9, 2, 3], [4, 2, 7]]
