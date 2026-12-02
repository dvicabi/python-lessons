# תרגיל 98 | צבירה לפי שארית חלוקה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 4
b = 7
c = 1
numbers = [9, 6, 5, 6]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
        t = j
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
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 10 17 1
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=10, b=17, c=1
