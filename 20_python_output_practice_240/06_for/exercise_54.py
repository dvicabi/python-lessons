# תרגיל 54 | החלטה על סמך ניקוד קודם
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים points, debt, bonus.
# רשמו גם את הערכים שלהם בסיום התוכנית.

points = 7
debt = 7
bonus = 0

for i in range(9, 0, -2):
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
print("FINAL", points, debt, bonus)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 9 22 7 2
# 7 33 7 11
# 5 30 6 13
# 3 27 5 15
# 1 24 4 17
# FINAL 24 4 17
# <<< END EXPECTED OUTPUT
# ערכים סופיים: points=24, debt=4, bonus=17
