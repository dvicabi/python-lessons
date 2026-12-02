# תרגיל 88 | אתגר מסכם עם שלושה משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 3
b = 6
c = 1
numbers = [8, 5, 4, 5, 8]

i = 0
while i < len(numbers):
    v = numbers[i]
    t = i
    if (a + b + v) % 3 == 0:
        c += v
    else:
        c += 1
    if c > a:
        if c % 2 == 0:
            a += 2
            b -= 1
        else:
            b += v
    elif a == c:
        a -= 1
    else:
        a += t + 1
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
# FINAL 8 14 14
# LIST [10, 12, 12, 18, 22]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=8, b=14, c=14, numbers=[10, 12, 12, 18, 22]
