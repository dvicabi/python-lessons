# תרגיל 144 | החלטה על סמך ניקוד קודם
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים points, debt, bonus.
# רשמו גם את הערכים שלהם בסיום התוכנית.

points = 8
debt = 5
bonus = 0
numbers = [6, 2, 9, 9]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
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
        if (points + bonus) % 2 == 0:
            numbers[j] += 1
        else:
            numbers[j] -= 1
    print(i, points, debt, bonus)
print("FINAL", points, debt, bonus)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 75 5 16
# 1 113 5 25
# 2 146 5 27
# 3 146 5 27
# FINAL 146 5 27
# LIST [6, 3, 9, 8]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: points=146, debt=5, bonus=27, numbers=[6, 3, 9, 8]
