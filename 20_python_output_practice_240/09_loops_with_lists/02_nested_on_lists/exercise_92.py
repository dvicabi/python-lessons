# תרגיל 92 | שילוב תנאים לוגיים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 3
b = 5
c = 1
numbers = [9, 6, 5, 6]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
        t = j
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
    print(i, a, b, c)
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 18 0 2
# 1 18 -3 2
# 2 18 -5 2
# 3 18 -5 2
# FINAL 18 -5 2
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=18, b=-5, c=2
