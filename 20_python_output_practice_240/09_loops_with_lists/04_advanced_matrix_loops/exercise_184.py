# תרגיל 184 | החלטה על סמך ניקוד קודם
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים points, debt, bonus.
# רשמו גם את הערכים שלהם בסיום התוכנית.

points = 5
debt = 7
bonus = 0
matrix = [[5, 1, 6], [9, 6, 3], [4, 2, 9]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 4):
            v = matrix[i][j] + k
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
            if (points + debt) % 2 == 0:
                matrix[i][j] += 1
            else:
                matrix[i][j] -= 1
    print(i, points, debt, bonus)
print("FINAL", points, debt, bonus)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 75 5 33
# 1 186 4 70
# 2 277 3 105
# FINAL 277 3 105
# MATRIX [[6, 2, 7], [8, 7, 4], [3, 1, 10]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: points=277, debt=3, bonus=105, matrix=[[6, 2, 7], [8, 7, 4], [3, 1, 10]]
