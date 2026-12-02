# תרגיל 130 | עדכון לפי זוגיות של שני משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים x, y, switches.
# רשמו גם את הערכים שלהם בסיום התוכנית.

x = 5
y = 4
switches = 0
numbers = [5, 1, 8, 8, 1, 5]

i = 0
while i < len(numbers):
    v = numbers[i]
    if (x + v) % 2 == 0:
        x += y
        if x % 3 == 0:
            y += 2
        else:
            switches += 1
    else:
        y -= v
    if (y + switches) % 2 != 0:
        x -= 2
    else:
        switches += 2
    if y > switches:
        numbers[i] = v + 2
    else:
        numbers[i] = v - 2
    print(i, x, y, switches)
    i += 1
print("FINAL", x, y, switches)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 9 6 2
# 1 15 8 4
# 2 15 0 6
# 3 15 -8 8
# 4 5 -8 9
# 5 -5 -6 9
# FINAL -5 -6 9
# LIST [7, 3, 6, 6, -1, 3]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: x=-5, y=-6, switches=9, numbers=[7, 3, 6, 6, -1, 3]
