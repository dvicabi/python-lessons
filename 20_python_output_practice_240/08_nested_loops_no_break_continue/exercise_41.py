# תרגיל 41 | אתגר מסכם עם שלושה משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 5
b = 6
c = 0

i = 1
while i <= 3:
    for j in range(1, i + 2):
        v = i * j
        t = j - 1
        if (a + b + v) % 3 == 0:
            c += v
        else:
            c += 1
        if c > a:
            if c % 2 == 0:
                a += 2
                b -= 1
            else:
                b += v
        elif a == c:
            a -= 1
        else:
            a += t + 1
    print(i, a, b, c)
    i += 1
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 8 6 2
# 2 14 6 5
# 3 24 6 14
# FINAL 24 6 14
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=24, b=6, c=14
