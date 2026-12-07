# -*- coding: utf-8 -*-
# תרגיל 06 | לולאות | עיבוד ספרות ושינוי מצב
# מה הפלט המדויק? חשבו לפני הרצה.
# עקבו אחרי n, d, left, right, turns בכל איטרציה.

n = 50736
left = 1
right = 4
turns = 0
while n > 0:
    d = n % 10
    if d >= right:
        left += d - right
        if left % 2 == 0:
            turns += 1
    else:
        right -= d
    if left > right:
        right += left % 3
    elif d == 0:
        left += 2
    else:
        left -= 1
    n //= 10
    print(d, left, right, turns)
print("FINAL", n, left, right, turns)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 6 2 4 0
# 3 2 3 0
# 7 6 3 1
# 0 6 3 1
# 5 8 5 2
# FINAL 0 8 5 2
# <<< END EXPECTED OUTPUT
