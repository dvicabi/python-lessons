# תרגיל 48 | שילוב תנאים לוגיים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 2
b = 5
c = 1

i = 1
while i <= 4:
    for j in range(1, 3):
        k = 1
        while k <= j + 1:
            v = i + j + k
            t = k - 1
            if v >= 4 and a <= b:
                a += v
                if a % 2 == 0:
                    c += 1
            else:
                b += 2
            if c % 2 == 0:
                b -= t + 1
            else:
                a += 1
            k += 1
    i += 1
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 14 9 2
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=14, b=9, c=2
