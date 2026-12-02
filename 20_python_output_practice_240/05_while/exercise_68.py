# תרגיל 68 | בחירה לפי שני תנאים לוגיים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים points, shield, damage.
# רשמו גם את הערכים שלהם בסיום התוכנית.

points = 5
shield = 6
damage = 2

i = 2
while i <= 7:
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
    i += 2
print("FINAL", points, shield, damage)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 3 7 3
# <<< END EXPECTED OUTPUT
# ערכים סופיים: points=3, shield=7, damage=3
