# תרגיל 60 | עדכון לפי זוגיות של שני משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים x, y, switches.
# רשמו גם את הערכים שלהם בסיום התוכנית.

x = 6
y = 7
switches = 0

for i in range(7, 0, -1):
    v = i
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
    print(i, x, y, switches)
print("FINAL", x, y, switches)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 7 6 0 2
# 6 6 2 4
# 5 4 -3 4
# 4 1 -3 7
# 3 -4 -3 8
# 2 -7 -3 11
# 1 -12 -3 12
# FINAL -12 -3 12
# <<< END EXPECTED OUTPUT
# ערכים סופיים: x=-12, y=-3, switches=12
