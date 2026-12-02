# תרגיל 49 | מעקב אחר ערכים משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 3
b = 7
c = 2

i = 1
while i <= 3:
    for j in range(1, i + 2):
        v = i * j
        t = j - 1
        if (v + c) % 2 == 0:
            a += v - b
            if a < 0:
                a = -a
        else:
            b += 2
        if a >= b:
            c += t + 1
        else:
            c -= 1
    i += 1
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 1 13 -7
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=1, b=13, c=-7
