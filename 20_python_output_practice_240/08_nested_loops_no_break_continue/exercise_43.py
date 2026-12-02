# תרגיל 43 | השוואה בין משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 2
b = 5
c = 2

i = 1
while i <= 3:
    for j in range(1, i + 2):
        v = i * j
        t = j - 1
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
    i += 1
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 -1 3 3
# 2 1 -1 9
# 3 9 1 21
# FINAL 9 1 21
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=9, b=1, c=21
