# תרגיל 93 | מעקב אחר ערכים משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 4
b = 7
c = 2
numbers = [3, 9, 8, 9]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
        t = j
        if (v + c) % 2 == 0:
            a += v - b
            if a < 0:
                a = -a
        else:
            b += 2
        if a >= b:
            c += t + 1
        else:
            c -= 1
    print(i, a, b, c)
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 9 11 6
# 1 9 15 4
# 2 9 17 3
# 3 9 17 3
# FINAL 9 17 3
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=9, b=17, c=3
