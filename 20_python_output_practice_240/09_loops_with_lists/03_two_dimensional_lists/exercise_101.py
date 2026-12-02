# תרגיל 101 | עדכונים תלויים בסדר הביצוע
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 3
b = 4
c = 0
matrix = [[7, 3, 8], [2, 8, 5]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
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
        if a > b:
            matrix[i][j] = v + 1
        else:
            matrix[i][j] = v - 1
    print(i, a, b, c)
print("FINAL", a, b, c)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 9 6 0
# 1 16 8 3
# FINAL 16 8 3
# MATRIX [[8, 4, 9], [3, 9, 6]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=16, b=8, c=3, matrix=[[8, 4, 9], [3, 9, 6]]
