# תרגיל 09 | צבירה לפי שארית חלוקה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 5
b = 7
c = 0

for i in range(1, 4):
    for j in range(1, 3):
        for k in range(1, j + 2):
            v = i * j + k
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
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 32 62 9
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=32, b=62, c=9
