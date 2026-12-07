# -*- coding: utf-8 -*-
# תרגיל 04 | תנאים | סדר בדיקות
# מה הפלט המדויק? חשבו לפני הרצה.
# רשמו איזה ענף מתבצע בכל בדיקה ועקבו אחרי x, y, z.

x = 12
y = 7
z = 3
if x // y == 1 and y % z == 1:
    y = x - y
    if y > z:
        z = y - z
    else:
        x += z
else:
    x -= 2
if x % (z + 1) == 0 or y == z:
    y += x // (z + 1)
    if y > x:
        x = y - z
else:
    z += y
if x > y:
    print("A", x - y)
else:
    print("B", y - x)
print(x, y, z)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# A 3
# 12 9 2
# <<< END EXPECTED OUTPUT
