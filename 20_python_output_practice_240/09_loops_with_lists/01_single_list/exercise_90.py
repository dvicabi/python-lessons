# תרגיל 90 | השוואה בין משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 5
b = 5
c = 0
numbers = [5, 2, 1, 2, 5]

i = 0
while i < len(numbers):
    v = numbers[i]
    t = i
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
    if a % 2 == 0:
        numbers[i] = v + c
    else:
        numbers[i] = v - b
    i += 1
print("FINAL", a, b, c)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 0 8 3
# LIST [5, 4, -5, -5, 8]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=0, b=8, c=3, numbers=[5, 4, -5, -5, 8]
