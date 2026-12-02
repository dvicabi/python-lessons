# תרגיל 110 | מעקב אחר ערכים משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 2
b = 7
c = 0
matrix = [[7, 3, 8], [2, 8, 5], [6, 4, 2]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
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
        if a > b:
            matrix[i][j] = v + 1
        else:
            matrix[i][j] = v - 1
print("FINAL", a, b, c)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 10 13 -9
# MATRIX [[6, 2, 7], [1, 7, 4], [5, 3, 1]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=10, b=13, c=-9, matrix=[[6, 2, 7], [1, 7, 4], [5, 3, 1]]
