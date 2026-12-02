# תרגיל 84 | חלוקה למקרים ועדכון מצטבר
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 4
b = 3
c = 0
numbers = [5, 2, 1, 2, 5]

i = 0
while i < len(numbers):
    v = numbers[i]
    t = i
    if v % 3 == 0:
        a += b
        if a > 10:
            a //= 2
    elif v % 2 == 0:
        b += t + 1
    else:
        c += v
    if (a + b) % 2 == 0:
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
# 0 4 2 5
# 1 4 4 7
# 2 4 4 10
# 3 4 8 12
# 4 4 8 19
# FINAL 4 8 19
# LIST [10, 9, 11, 14, 24]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=4, b=8, c=19, numbers=[10, 9, 11, 14, 24]
