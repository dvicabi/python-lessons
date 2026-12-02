# תרגיל 165 | ספירת רצפים ותיקון ערך
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים streak, best, resets.
# רשמו גם את הערכים שלהם בסיום התוכנית.

streak = 4
best = 3
resets = 1
matrix = [[6, 2, 7], [1, 7, 4]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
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
        if streak >= best:
            matrix[i][j] = v + resets % 3
        else:
            matrix[i][j] = v - 1
    print(i, streak, best, resets)
print("FINAL", streak, best, resets)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 2 4 4
# 1 5 5 6
# FINAL 5 5 6
# MATRIX [[5, 1, 6], [0, 7, 4]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: streak=5, best=5, resets=6, matrix=[[5, 1, 6], [0, 7, 4]]
