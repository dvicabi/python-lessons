# תרגיל 45 | השפעת שינוי על התנאי הבא
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 4
b = 4
c = 1

i = 1
while i <= 3:
    for j in range(1, i + 2):
        v = i * j
        t = j - 1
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
    print(i, a, b, c)
    i += 1
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 3 3 2
# 2 3 3 8
# 3 8 4 10
# FINAL 8 4 10
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=8, b=4, c=10
