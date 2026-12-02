# תרגיל 60 | עדכון לפי זוגיות של שני משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים x, y, switches.
# רשמו גם את הערכים שלהם בסיום התוכנית.

x = 3
y = 3
switches = 0

i = 1
while i <= 3:
    j = 1
    while j <= 2:
        for k in range(1, j + 2):
            v = i * j + k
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
    i += 1
print("FINAL", x, y, switches)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 -4 -7 6
# 2 -50 -13 12
# 3 -98 -25 17
# FINAL -98 -25 17
# <<< END EXPECTED OUTPUT
# ערכים סופיים: x=-98, y=-25, switches=17
