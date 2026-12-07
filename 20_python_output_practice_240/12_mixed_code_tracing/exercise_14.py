# -*- coding: utf-8 -*-
# תרגיל 14 | פונקציות | פלט בזמן קריאה וערך החזרה
# מה הפלט המדויק? חשבו לפני הרצה.
# עקבו אחרי x, step בכל קריאה ואחרי a, b מחוץ לפונקציה.

def adjust(x, step):
    x += step
    if x % 2 == 0:
        print("E", x)
        x //= 2
    else:
        print("O", x)
        x += 1
    return x - step

a = 5
b = adjust(a, 3)
print("A", a, b)
a = adjust(b + 1, 2)
print("B", a, b)
print(adjust(a + b, 1))
print("FINAL", a, b)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# E 8
# A 5 1
# E 4
# B 0 1
# E 2
# 0
# FINAL 0 1
# <<< END EXPECTED OUTPUT
