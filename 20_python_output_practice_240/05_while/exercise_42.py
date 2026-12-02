# תרגיל 42 | השוואה בין משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 3
b = 5
c = 1

i = 2
while i <= 8:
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
    print(i, a, b, c)
    i += 2
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 2 1 6 1
# 4 -3 4 1
# 6 -1 2 1
# 8 1 3 1
# FINAL 1 3 1
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=1, b=3, c=1
