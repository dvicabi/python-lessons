# תרגיל 107 | תנאי משולב ותנאי פנימי
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 4
b = 6
c = 0
matrix = [[1, 6, 2], [5, 2, 8]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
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
        if a > b:
            matrix[i][j] = v + 1
        else:
            matrix[i][j] = v - 1
print("FINAL", a, b, c)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 7 12 -4
# MATRIX [[0, 5, 1], [4, 1, 7]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=7, b=12, c=-4, matrix=[[0, 5, 1], [4, 1, 7]]
