# תרגיל 30 | בחירה לפי שני תנאים לוגיים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים points, shield, damage.
# רשמו גם את הערכים שלהם בסיום התוכנית.

points = 2
shield = 8
damage = 2

for i in range(1, 4):
    for j in range(1, 3):
        for k in range(1, j + 2):
            v = i + j + k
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
print("FINAL", points, shield, damage)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 26 3 3
# <<< END EXPECTED OUTPUT
# ערכים סופיים: points=26, shield=3, damage=3
