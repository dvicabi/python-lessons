# תרגיל 47 | אתגר מסכם עם שלושה משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 4
b = 6
c = 0

for i in range(1, 7):
    v = i
    t = i - 1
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
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 25 6 6
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=25, b=6, c=6
