# תרגיל 104 | השוואה בין משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 6
b = 5
c = 0
matrix = [[4, 9, 5], [8, 5, 2], [3, 1, 8]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
        t = j
        if v > b:
            a += 2
        elif v == b:
            a += v
        else:
            a -= v
        if a >= 0:
            if (a + t) % 2 == 0:
                b += 1
            else:
                c += v
        else:
            b -= 2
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
# 0 -1 4 9
# 1 1 5 19
# 2 -1 -1 19
# FINAL -1 -1 19
# MATRIX [[3, 8, 4], [7, 4, 1], [2, 0, 7]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=-1, b=-1, c=19, matrix=[[3, 8, 4], [7, 4, 1], [2, 0, 7]]
