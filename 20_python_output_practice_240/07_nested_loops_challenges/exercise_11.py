# תרגיל 11 | תנאי משולב ותנאי פנימי
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 2
b = 6
c = 2

for i in range(1, 4):
    for j in range(1, 3):
        for k in range(1, j + 2):
            v = i * j + k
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
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 12 27 -10
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=12, b=27, c=-10
