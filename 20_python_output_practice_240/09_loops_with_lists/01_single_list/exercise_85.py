# תרגיל 85 | שילוב תנאים לוגיים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 5
b = 5
c = 1
numbers = [8, 5, 4, 5, 8]

for i in range(len(numbers)):
    v = numbers[i]
    t = i
    if v >= 4 and a <= b:
        a += v
        if a % 2 == 0:
            c += 1
    else:
        b += 2
    if c % 2 == 0:
        b -= t + 1
    else:
        a += 1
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
# 0 14 5 1
# 1 15 7 1
# 2 16 9 1
# 3 17 11 1
# 4 18 13 1
# FINAL 18 13 1
# LIST [9, -2, 5, -6, 9]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=18, b=13, c=1, numbers=[9, -2, 5, -6, 9]
