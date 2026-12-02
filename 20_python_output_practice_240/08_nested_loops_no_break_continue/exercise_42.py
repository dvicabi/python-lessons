# תרגיל 42 | תנאים על ערכים זוגיים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 6
b = 3
c = 1

i = 1
while i <= 4:
    for j in range(1, 3):
        k = 1
        while k <= j + 1:
            v = i + j + k
            t = k - 1
            if v % 2 == 0:
                a += v
                if a > b:
                    c += 1
            else:
                a -= 1
            if a % 3 == 0:
                b += v
            else:
                b -= 1
            k += 1
    print(i, a, b, c)
    i += 1
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 18 16 4
# 2 25 17 6
# 3 43 32 9
# 4 54 45 11
# FINAL 54 45 11
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=54, b=45, c=11
