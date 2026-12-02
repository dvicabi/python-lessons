# תרגיל 83 | תנאי משולב ותנאי פנימי
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 3
b = 6
c = 2
numbers = [2, 8, 7, 8, 2]

for i in range(len(numbers)):
    v = numbers[i]
    t = i
    if v + t >= a:
        a += 3
    else:
        a -= 2
    if a % 2 == 0 or v % 3 == 0:
        b += 2
        if b > a:
            c -= 1
        else:
            c += v
    else:
        b -= 1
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
# 0 1 5 2
# 1 4 7 1
# 2 7 6 1
# 3 10 8 9
# 4 8 10 8
# FINAL 8 10 8
# LIST [-3, 9, 1, 17, 10]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=8, b=10, c=8, numbers=[-3, 9, 1, 17, 10]
