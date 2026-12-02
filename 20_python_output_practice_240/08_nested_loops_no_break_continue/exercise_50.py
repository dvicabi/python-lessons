# תרגיל 50 | עדכונים תלויים בסדר הביצוע
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 4
b = 4
c = 0

i = 1
while i <= 4:
    for j in range(1, 3):
        k = 1
        while k <= j + 1:
            v = i + j + k
            t = k - 1
            if v > 3:
                b += 1
                if (v + b) % 3 == 0:
                    a += b
                else:
                    a -= 2
            else:
                a += v
            if a % 2 == 0:
                c += 2
            elif a < b:
                b -= 1
            else:
                c -= 1
            k += 1
    i += 1
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 93 23 -8
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=93, b=23, c=-8
