# תרגיל 86 | מעקב אחר ערכים משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 6
b = 7
c = 2
numbers = [2, 8, 7, 8, 2]

i = 0
while i < len(numbers):
    v = numbers[i]
    t = i
    if (v + c) % 2 == 0:
        a += v - b
        if a < 0:
            a = -a
    else:
        b += 2
    if a >= b:
        c += t + 1
    else:
        c -= 1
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
# FINAL 10 13 -3
# LIST [-5, -1, -4, -5, -1]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=10, b=13, c=-3, numbers=[-5, -1, -4, -5, -1]
