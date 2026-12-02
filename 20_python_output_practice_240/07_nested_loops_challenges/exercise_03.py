# תרגיל 03 | שילוב תנאים לוגיים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 4
b = 5
c = 0

for i in range(1, 4):
    j = 1
    while j <= i + 1:
        v = i + j
        t = j - 1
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
        j += 1
    print(i, a, b, c)
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 4 6 0
# 2 10 9 1
# 3 16 6 2
# FINAL 16 6 2
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=16, b=6, c=2
