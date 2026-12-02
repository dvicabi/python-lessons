# תרגיל 68 | בחירה לפי שני תנאים לוגיים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים points, shield, damage.
# רשמו גם את הערכים שלהם בסיום התוכנית.

points = 7
shield = 7
damage = 2

for i in range(7, 0, -1):
    v = i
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
# FINAL 16 3 -1
# <<< END EXPECTED OUTPUT
# ערכים סופיים: points=16, shield=3, damage=-1
