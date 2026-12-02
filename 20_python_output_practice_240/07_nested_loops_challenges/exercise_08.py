# תרגיל 08 | השוואה בין משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 4
b = 5
c = 2

for i in range(1, 5):
    for j in range(1, 3):
        for k in range(1, j + 2):
            v = i * j + k
            t = k - 1
            if v > b:
                a += 2
            elif v == b:
                a += v
            else:
                a -= v
            if a >= 0:
                if (a + t) % 2 == 0:
                    b += 1
                else:
                    c += v
            else:
                b -= 2
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 20 10 44
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=20, b=10, c=44
