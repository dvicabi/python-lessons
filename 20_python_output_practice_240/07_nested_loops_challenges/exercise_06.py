# תרגיל 06 | אתגר מסכם עם שלושה משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 2
b = 6
c = 0

for i in range(1, 5):
    j = 1
    while j <= i + 1:
        v = i + j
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
        j += 1
    print(i, a, b, c)
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 5 5 4
# 2 6 9 11
# 3 10 18 24
# 4 14 36 45
# FINAL 14 36 45
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=14, b=36, c=45
