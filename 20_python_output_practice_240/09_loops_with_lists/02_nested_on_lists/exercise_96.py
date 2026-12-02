# תרגיל 96 | תנאים על ערכים זוגיים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 2
b = 3
c = 2
numbers = [3, 9, 8, 9]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
        t = j
        if v % 2 == 0:
            a += v
            if a > b:
                c += 1
        else:
            a -= 1
        if a % 3 == 0:
            b += v
        else:
            b -= 1
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 41 34 5
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=41, b=34, c=5
