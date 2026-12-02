# תרגיל 89 | תנאים על ערכים זוגיים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 4
b = 3
c = 2
numbers = [2, 8, 7, 8, 2]

for i in range(len(numbers)):
    v = numbers[i]
    t = i
    if v % 2 == 0:
        a += v
        if a > b:
            c += 1
    else:
        a -= 1
    if a % 3 == 0:
        b += v
    else:
        b -= 1
    if a % 2 == 0:
        numbers[i] = v + c
    else:
        numbers[i] = v - b
print("FINAL", a, b, c)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 23 10 6
# LIST [5, 12, 4, -3, -8]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=23, b=10, c=6, numbers=[5, 12, 4, -3, -8]
