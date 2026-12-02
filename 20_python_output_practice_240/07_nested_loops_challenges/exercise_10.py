# תרגיל 10 | השפעת שינוי על התנאי הבא
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 6
b = 4
c = 1

for i in range(1, 5):
    for j in range(1, 3):
        for k in range(1, j + 2):
            v = i * j + k
            t = k - 1
            if v % 2 != 0:
                c += 1
                if c % 2 == 0:
                    a += v
                else:
                    b += v
            if a > b:
                a -= 2
            elif a == b:
                c += 2
            else:
                b -= 1
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 24 31 17
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=24, b=31, c=17
