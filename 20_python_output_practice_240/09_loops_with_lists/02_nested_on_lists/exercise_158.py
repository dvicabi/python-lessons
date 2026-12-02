# תרגיל 158 | בחירה לפי שני תנאים לוגיים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים points, shield, damage.
# רשמו גם את הערכים שלהם בסיום התוכנית.

points = 8
shield = 5
damage = 2
numbers = [3, 8, 6, 6]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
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
        if (points + damage) % 2 == 0:
            numbers[j] += 1
        else:
            numbers[j] -= 1
print("FINAL", points, shield, damage)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 33 3 3
# LIST [3, 9, 6, 5]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: points=33, shield=3, damage=3, numbers=[3, 9, 6, 5]
