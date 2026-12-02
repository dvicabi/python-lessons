# תרגיל 198 | בחירה לפי שני תנאים לוגיים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים points, shield, damage.
# רשמו גם את הערכים שלהם בסיום התוכנית.

points = 5
shield = 7
damage = 2
matrix = [[6, 2, 7], [1, 7, 4], [5, 3, 1]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 4):
            v = matrix[i][j] + k
            if v >= 4 and (points + damage) % 2 == 0:
                points += v
                if shield > 2:
                    shield -= 2
                else:
                    damage += 1
            else:
                damage += v % 3
            if shield < damage or points % 5 == 0:
                points -= 2
                shield += 1
            else:
                damage -= 1
            if (points + shield) % 2 == 0:
                matrix[i][j] += 1
            else:
                matrix[i][j] -= 1
print("FINAL", points, shield, damage)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 42 4 12
# MATRIX [[3, -1, 4], [-2, 8, 3], [6, 2, 2]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: points=42, shield=4, damage=12, matrix=[[3, -1, 4], [-2, 8, 3], [6, 2, 2]]
