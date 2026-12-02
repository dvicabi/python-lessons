# תרגיל 12 | חלוקה למקרים ועדכון מצטבר
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 3
b = 3
c = 0

for i in range(1, 5):
    for j in range(1, 3):
        for k in range(1, j + 2):
            v = i * j + k
            t = k - 1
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
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 7 9 77
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=7, b=9, c=77
