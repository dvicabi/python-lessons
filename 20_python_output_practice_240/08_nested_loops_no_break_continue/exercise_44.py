# תרגיל 44 | צבירה לפי שארית חלוקה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 3
b = 7
c = 0

i = 1
while i <= 4:
    for j in range(1, 3):
        k = 1
        while k <= j + 1:
            v = i + j + k
            t = k - 1
            if (a + v) % 3 == 0:
                b += v
                if b % 2 == 0:
                    c += t + 1
            else:
                b -= t + 1
            if b > a:
                a += 2
            else:
                a -= 1
            k += 1
    print(i, a, b, c)
    i += 1
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 10 8 3
# 2 5 -1 3
# 3 6 17 4
# 4 16 24 6
# FINAL 16 24 6
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=16, b=24, c=6
