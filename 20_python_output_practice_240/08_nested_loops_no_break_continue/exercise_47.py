# תרגיל 47 | חלוקה למקרים ועדכון מצטבר
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 6
b = 3
c = 0

i = 1
while i <= 3:
    for j in range(1, i + 2):
        v = i * j
        t = j - 1
        if v % 3 == 0:
            a += b
            if a > 10:
                a //= 2
        elif v % 2 == 0:
            b += t + 1
        else:
            c += v
        if (a + b) % 2 == 0:
            c += 2
        else:
            b -= 1
    i += 1
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 6 6 15
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=6, b=6, c=15
