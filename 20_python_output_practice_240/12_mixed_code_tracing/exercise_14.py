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
a = adjust(b + 2, 2)
print("B", a, b)
print(adjust(a + b, 1))
print("FINAL", a, b)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# E 8
# A 5 1
# O 5
# B 4 1
# E 6
# 2
# FINAL 4 1
# <<< END EXPECTED OUTPUT
