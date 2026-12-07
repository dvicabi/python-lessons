# -*- coding: utf-8 -*-
# תרגיל 03 | תנאים | תנאים עצמאיים
# מה הפלט המדויק? חשבו לפני הרצה.
# עקבו אחרי a, b, c לאחר כל תנאי.

a = 8
b = 5
c = 2
if (a + b) % 2 == 1:
    a -= c
    if a > b:
        b += 2
    else:
        c += 3
else:
    b -= 1
if a < b:
    c += b - a
elif a == b:
    a += c
else:
    b = c
if (a + c) % 3 == 0:
    a += b
else:
    c -= 1
print(a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 13 7 3
# <<< END EXPECTED OUTPUT
