# -*- coding: utf-8 -*-
# תרגיל 16 | רקורסיה | כניסה וחזרה מקריאות
# מה הפלט המדויק? חשבו לפני הרצה.
# ציירו עץ קריאות ורשמו את n, acc, result בכל מסגרת.

def trace(n, acc):
    print("IN", n, acc)
    if n <= 1:
        return acc + n
    if n % 2 == 0:
        result = trace(n // 2, acc + n)
    else:
        result = trace(n - 2, acc - 1)
    print("OUT", n, result)
    return result - n

print("FIRST", trace(6, 2))
print("SECOND", trace(5, 4))

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# IN 6 2
# IN 3 8
# IN 1 7
# OUT 3 8
# OUT 6 5
# FIRST -1
# IN 5 4
# IN 3 3
# IN 1 2
# OUT 3 3
# OUT 5 0
# SECOND -5
# <<< END EXPECTED OUTPUT
