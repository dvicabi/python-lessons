# תרגיל 81 | צבירה לפי שארית חלוקה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 6
b = 7
c = 0
numbers = [5, 2, 1, 2, 5]

for i in range(len(numbers)):
    v = numbers[i]
    t = i
    if (a + v) % 3 == 0:
        b += v
        if b % 2 == 0:
            c += t + 1
    else:
        b -= t + 1
    if b > a:
        a += 2
    else:
        a -= 1
    if a % 2 == 0:
        numbers[i] = v + c
    else:
        numbers[i] = v - b
    print(i, a, b, c)
print("FINAL", a, b, c)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 5 6 0
# 1 4 4 0
# 2 3 1 0
# 3 2 -3 0
# 4 1 -8 0
# FINAL 1 -8 0
# LIST [-1, 2, 0, 2, 13]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=1, b=-8, c=0, numbers=[-1, 2, 0, 2, 13]
