# -*- coding: utf-8 -*-
# תרגיל 02 | יסודות | שינוי משתנים וסדר חישוב
# מה הפלט המדויק? חשבו לפני הרצה.
# הכינו טבלת מעקב למשתנים a, b, c, text.

a = 19
b = 4
c = a // b
text = str(a % b) + str(c)
a = b + c
b = a - b * 2
c = a % (b + 3)
print(text, a, b, c)
print(str(c) * 2 + str(a - b))

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 34 8 0 2
# 228
# <<< END EXPECTED OUTPUT
