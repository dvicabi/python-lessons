# תרגיל 60 | עדכון לפי זוגיות של שני משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים x, y, switches.
# רשמו גם את הערכים שלהם בסיום התוכנית.

x = 4
y = 6
switches = 0

i = 2
while i <= 7:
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
    i += 2
print("FINAL", x, y, switches)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 2 8 6 1
# 4 14 6 4
# 6 18 6 5
# FINAL 18 6 5
# <<< END EXPECTED OUTPUT
# ערכים סופיים: x=18, y=6, switches=5
