# תרגיל 117 | מעקב אחר ערכים משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 5
b = 7
c = 0
matrix = [[2, 7, 3], [6, 3, 9]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 3):
            v = matrix[i][j] + k
            t = k - 1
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
            if c % 2 == 0:
                matrix[i][j] += 1
            else:
                matrix[i][j] -= 1
print("FINAL", a, b, c)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 3 19 -12
# MATRIX [[2, 7, 3], [6, 3, 9]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=3, b=19, c=-12, matrix=[[2, 7, 3], [6, 3, 9]]
