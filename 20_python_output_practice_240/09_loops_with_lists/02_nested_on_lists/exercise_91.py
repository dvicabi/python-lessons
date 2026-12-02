# תרגיל 91 | חלוקה למקרים ועדכון מצטבר
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 2
b = 3
c = 0
numbers = [6, 3, 2, 3]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
        t = j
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
    print(i, a, b, c)
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 10 4 2
# 1 7 3 9
# 2 7 3 16
# 3 7 3 16
# FINAL 7 3 16
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=7, b=3, c=16
