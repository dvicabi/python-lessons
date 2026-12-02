# תרגיל 94 | עדכונים תלויים בסדר הביצוע
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 5
b = 4
c = 0
numbers = [6, 3, 2, 3]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
        t = j
        if v > 3:
            b += 1
            if (v + b) % 3 == 0:
                a += b
            else:
                a -= 2
        else:
            a += v
        if a % 2 == 0:
            c += 2
        elif a < b:
            b -= 1
        else:
            c -= 1
    print(i, a, b, c)
print("FINAL", a, b, c)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 -1 4 0
# 1 -5 4 0
# 2 -7 4 0
# 3 -7 4 0
# FINAL -7 4 0
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=-7, b=4, c=0
