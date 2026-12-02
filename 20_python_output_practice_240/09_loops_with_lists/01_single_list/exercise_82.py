# תרגיל 82 | השפעת שינוי על התנאי הבא
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 2
b = 4
c = 1
numbers = [8, 5, 4, 5, 8]

i = 0
while i < len(numbers):
    v = numbers[i]
    t = i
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
    if a % 2 == 0:
        numbers[i] = v + c
    else:
        numbers[i] = v - b
    print(i, a, b, c)
    i += 1
print("FINAL", a, b, c)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 2 3 1
# 1 5 3 2
# 2 3 3 2
# 3 3 7 3
# 4 3 6 3
# FINAL 3 6 3
# LIST [9, 2, 1, -2, 2]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=3, b=6, c=3, numbers=[9, 2, 1, -2, 2]
