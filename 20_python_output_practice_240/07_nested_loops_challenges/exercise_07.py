# תרגיל 07 | תנאים על ערכים זוגיים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 3
b = 3
c = 1

for i in range(1, 4):
    j = 1
    while j <= i + 1:
        v = i + j
        t = j - 1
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
        j += 1
    print(i, a, b, c)
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 4 1 2
# 2 6 8 3
# 3 14 17 5
# FINAL 14 17 5
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=14, b=17, c=5
