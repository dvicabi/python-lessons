# תרגיל 124 | החלטה על סמך ניקוד קודם
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים points, debt, bonus.
# רשמו גם את הערכים שלהם בסיום התוכנית.

points = 6
debt = 4
bonus = 0
numbers = [5, 1, 8, 8, 1, 5]

i = 0
while i < len(numbers):
    v = numbers[i]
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
    if debt > bonus:
        numbers[i] = v + 2
    else:
        numbers[i] = v - 2
    print(i, points, debt, bonus)
    i += 1
print("FINAL", points, debt, bonus)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 13 4 6
# 1 10 3 8
# 2 23 3 13
# 3 36 3 15
# 4 33 2 17
# 5 40 2 19
# FINAL 40 2 19
# LIST [3, -1, 6, 6, -1, 3]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: points=40, debt=2, bonus=19, numbers=[3, -1, 6, 6, -1, 3]
