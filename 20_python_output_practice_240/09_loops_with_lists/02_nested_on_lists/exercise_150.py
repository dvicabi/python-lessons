# תרגיל 150 | עדכון לפי זוגיות של שני משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים x, y, switches.
# רשמו גם את הערכים שלהם בסיום התוכנית.

x = 7
y = 5
switches = 0
numbers = [6, 2, 9, 9]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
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
        if (x + switches) % 2 == 0:
            numbers[j] += 1
        else:
            numbers[j] -= 1
    print(i, x, y, switches)
print("FINAL", x, y, switches)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 0 -18 3
# 1 -2 -36 5
# 2 -38 -36 8
# 3 -38 -36 8
# FINAL -38 -36 8
# LIST [6, 1, 7, 8]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: x=-38, y=-36, switches=8, numbers=[6, 1, 7, 8]
