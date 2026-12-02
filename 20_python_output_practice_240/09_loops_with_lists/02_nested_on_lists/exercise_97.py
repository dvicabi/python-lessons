# תרגיל 97 | השוואה בין משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 3
b = 5
c = 0
numbers = [6, 3, 2, 3]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
        t = j
        if v > b:
            a += 2
        elif v == b:
            a += v
        else:
            a -= v
        if a >= 0:
            if (a + t) % 2 == 0:
                b += 1
            else:
                c += v
        else:
            b -= 2
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL -7 4 8
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=-7, b=4, c=8
