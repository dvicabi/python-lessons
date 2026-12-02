# תרגיל 178 | בחירה לפי שני תנאים לוגיים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים points, shield, damage.
# רשמו גם את הערכים שלהם בסיום התוכנית.

points = 3
shield = 6
damage = 2
matrix = [[5, 1, 6], [9, 6, 3], [4, 2, 9]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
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
        if points >= shield:
            matrix[i][j] = v + damage % 3
        else:
            matrix[i][j] = v - 1
print("FINAL", points, shield, damage)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 22 1 0
# MATRIX [[4, 0, 8], [10, 7, 3], [4, 3, 9]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: points=22, shield=1, damage=0, matrix=[[4, 0, 8], [10, 7, 3], [4, 3, 9]]
