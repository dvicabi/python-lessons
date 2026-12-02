# תרגיל 54 | החלטה על סמך ניקוד קודם
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים points, debt, bonus.
# רשמו גם את הערכים שלהם בסיום התוכנית.

points = 5
debt = 6
bonus = 0

i = 2
while i <= 9:
    v = i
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
    print(i, points, debt, bonus)
    if points >= debt:
        i += 1
    else:
        i += 3
print("FINAL", points, debt, bonus)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 2 5 6 0
# 5 5 6 0
# 8 18 6 2
# 9 33 6 10
# FINAL 33 6 10
# <<< END EXPECTED OUTPUT
# ערכים סופיים: points=33, debt=6, bonus=10
