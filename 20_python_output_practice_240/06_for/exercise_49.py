# תרגיל 49 | השוואה בין משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 6
b = 5
c = 2

for i in range(2, 11, 2):
    v = i
    t = i - 1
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
# FINAL 6 5 32
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=6, b=5, c=32
