# תרגיל 164 | החלטה על סמך ניקוד קודם
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים points, debt, bonus.
# רשמו גם את הערכים שלהם בסיום התוכנית.

points = 3
debt = 6
bonus = 0
matrix = [[4, 9, 5], [8, 5, 2], [3, 1, 8]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
        if v >= debt:
            points += 2 * v
            if points % 2 == 0:
                bonus += debt
        else:
            debt -= 1
        if points >= 12 and bonus < points:
            points -= 3
            bonus += 2
        else:
            debt += 1
        if points >= debt:
            matrix[i][j] = v + bonus % 3
        else:
            matrix[i][j] = v - 1
    print(i, points, debt, bonus)
print("FINAL", points, debt, bonus)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 15 5 4
# 1 32 4 15
# 2 39 2 23
# FINAL 39 2 23
# MATRIX [[3, 11, 6], [8, 6, 2], [5, 2, 10]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: points=39, debt=2, bonus=23, matrix=[[3, 11, 6], [8, 6, 2], [5, 2, 10]]
