# תרגיל 22 | עדכון לפי זוגיות של שני משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים x, y, switches.
# רשמו גם את הערכים שלהם בסיום התוכנית.

x = 8
y = 8
switches = 0

for i in range(1, 4):
    j = 1
    while j <= i + 1:
        v = i * j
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
        j += 1
    print(i, x, y, switches)
print("FINAL", x, y, switches)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 13 7 3
# 2 13 -5 9
# 3 -11 -5 17
# FINAL -11 -5 17
# <<< END EXPECTED OUTPUT
# ערכים סופיים: x=-11, y=-5, switches=17
