# תרגיל 49 | עדכונים תלויים בסדר הביצוע
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 5
b = 4
c = 2

i = 3
while i <= 9:
    v = i
    t = i - 1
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
    if c % 2 == 0:
        i += 2
    else:
        i += 1
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 2 7 10
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=2, b=7, c=10
