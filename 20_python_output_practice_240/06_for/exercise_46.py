# תרגיל 46 | עדכונים תלויים בסדר הביצוע
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 3
b = 4
c = 2

for i in range(2, 12, 2):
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
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 31 8 3
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=31, b=8, c=3
