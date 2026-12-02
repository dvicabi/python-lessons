# תרגיל 118 | עדכונים תלויים בסדר הביצוע
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 6
b = 4
c = 1
matrix = [[4, 9, 5], [8, 5, 2], [3, 1, 8]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 4):
            v = matrix[i][j] + k
            t = k - 1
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
            if c % 2 == 0:
                matrix[i][j] += 1
            else:
                matrix[i][j] -= 1
print("FINAL", a, b, c)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 88 25 21
# MATRIX [[3, 8, 8], [7, 2, 1], [0, -2, 5]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=88, b=25, c=21, matrix=[[3, 8, 8], [7, 2, 1], [0, -2, 5]]
