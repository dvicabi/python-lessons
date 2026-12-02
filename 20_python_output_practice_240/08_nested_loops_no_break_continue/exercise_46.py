# תרגיל 46 | תנאי משולב ותנאי פנימי
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 5
b = 6
c = 2

i = 1
while i <= 4:
    for j in range(1, 3):
        k = 1
        while k <= j + 1:
            v = i + j + k
            t = k - 1
            if v + t >= a:
                a += 3
            else:
                a -= 2
            if a % 2 == 0 or v % 3 == 0:
                b += 2
                if b > a:
                    c -= 1
                else:
                    c += v
            else:
                b -= 1
            k += 1
    i += 1
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 10 34 -14
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=10, b=34, c=-14
