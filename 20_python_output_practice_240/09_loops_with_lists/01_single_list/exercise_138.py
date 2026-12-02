# תרגיל 138 | בחירה לפי שני תנאים לוגיים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים points, shield, damage.
# רשמו גם את הערכים שלהם בסיום התוכנית.

points = 6
shield = 4
damage = 2
numbers = [2, 7, 5, 5, 7, 2]

i = 0
while i < len(numbers):
    v = numbers[i]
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
    if shield > damage:
        numbers[i] = v + 2
    else:
        numbers[i] = v - 2
    i += 1
print("FINAL", points, shield, damage)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL -2 8 10
# LIST [4, 9, 3, 3, 5, 0]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: points=-2, shield=8, damage=10, numbers=[4, 9, 3, 3, 5, 0]
