# תרגיל 05 | עדכונים תלויים בסדר הביצוע
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 6
b = 4
c = 2

for i in range(1, 4):
    j = 1
    while j <= i + 1:
        v = i + j
        t = j - 1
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
        j += 1
    print(i, a, b, c)
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 11 4 3
# 2 17 6 3
# 3 20 10 5
# FINAL 20 10 5
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=20, b=10, c=5
