# תרגיל 87 | עדכונים תלויים בסדר הביצוע
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 2
b = 4
c = 0
numbers = [5, 2, 1, 2, 5]

for i in range(len(numbers)):
    v = numbers[i]
    t = i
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
    if a % 2 == 0:
        numbers[i] = v + c
    else:
        numbers[i] = v - b
print("FINAL", a, b, c)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 3 4 3
# LIST [7, 6, -3, -2, 1]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=3, b=4, c=3, numbers=[7, 6, -3, -2, 1]
