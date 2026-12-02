# תרגיל 95 | אתגר מסכם עם שלושה משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 6
b = 6
c = 1
numbers = [9, 6, 5, 6]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
        t = j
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
    print(i, a, b, c)
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 10 19 31
# 1 14 17 44
# 2 14 28 55
# 3 14 28 55
# FINAL 14 28 55
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=14, b=28, c=55
