# תרגיל 99 | השפעת שינוי על התנאי הבא
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 5
b = 4
c = 2
numbers = [3, 9, 8, 9]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
        t = j
        if v % 2 != 0:
            c += 1
            if c % 2 == 0:
                a += v
            else:
                b += v
        if a > b:
            a -= 2
        elif a == b:
            c += 2
        else:
            b -= 1
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 16 29 5
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=16, b=29, c=5
