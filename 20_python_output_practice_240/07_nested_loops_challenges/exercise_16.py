# תרגיל 16 | החלטה על סמך ניקוד קודם
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים points, debt, bonus.
# רשמו גם את הערכים שלהם בסיום התוכנית.

points = 2
debt = 8
bonus = 0

for i in range(1, 4):
    j = 1
    while j <= i + 1:
        v = i * j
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
        j += 1
    print(i, points, debt, bonus)
print("FINAL", points, debt, bonus)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 2 8 0
# 2 2 8 0
# 3 38 8 12
# FINAL 38 8 12
# <<< END EXPECTED OUTPUT
# ערכים סופיים: points=38, debt=8, bonus=12
