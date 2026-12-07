# -*- coding: utf-8 -*-
# תרגיל 05 | לולאות | קצב משתנה בלולאת while
# מה הפלט המדויק? חשבו לפני הרצה.
# עקבו אחרי i, a, b, total בכל איטרציה.

i = 1
a = 3
b = 8
total = 0
while i <= 9:
    if (a + i) % 3 == 0:
        b -= i
        if b < a:
            a += 2
    else:
        a += i % 4
    if b % 2 == 0:
        total += a - b
        i += 2
    else:
        total += b + 1
        i += 1
    print(i, a, b, total)
print("FINAL", i, a, b, total)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 3 4 8 -4
# 5 7 8 -5
# 6 9 3 -1
# 7 11 -3 -3
# 9 13 -10 20
# 11 14 -10 44
# FINAL 11 14 -10 44
# <<< END EXPECTED OUTPUT
