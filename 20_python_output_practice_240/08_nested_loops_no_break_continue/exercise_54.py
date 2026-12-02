# תרגיל 54 | החלטה על סמך ניקוד קודם
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים points, debt, bonus.
# רשמו גם את הערכים שלהם בסיום התוכנית.

points = 4
debt = 3
bonus = 0

i = 1
while i <= 3:
    j = 1
    while j <= 2:
        for k in range(1, j + 2):
            v = i * j + k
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
    i += 1
print("FINAL", points, debt, bonus)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 22 4 11
# 2 51 3 27
# 3 102 3 43
# FINAL 102 3 43
# <<< END EXPECTED OUTPUT
# ערכים סופיים: points=102, debt=3, bonus=43
