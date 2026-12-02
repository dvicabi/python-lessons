# תרגיל 100 | תנאי משולב ותנאי פנימי
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 6
b = 6
c = 0
numbers = [6, 3, 2, 3]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
        t = j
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
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 9 12 25
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=9, b=12, c=25
