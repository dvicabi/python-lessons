# תרגיל 185 | ספירת רצפים ותיקון ערך
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים streak, best, resets.
# רשמו גם את הערכים שלהם בסיום התוכנית.

streak = 6
best = 4
resets = 1
matrix = [[7, 3, 8], [2, 8, 5]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 3):
            v = matrix[i][j] + k
            if v % 3 != 0:
                streak += 1
                if streak > best:
                    best = streak
            else:
                streak = 0
                resets += 1
            if best % 2 == 0:
                resets += 1
            elif streak == 0:
                best += 1
            if (streak + best) % 2 == 0:
                matrix[i][j] += 1
            else:
                matrix[i][j] -= 1
    print(i, streak, best, resets)
print("FINAL", streak, best, resets)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 1 10 6
# 1 1 10 15
# FINAL 1 10 15
# MATRIX [[9, 5, 8], [2, 8, 5]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: streak=1, best=10, resets=15, matrix=[[9, 5, 8], [2, 8, 5]]
