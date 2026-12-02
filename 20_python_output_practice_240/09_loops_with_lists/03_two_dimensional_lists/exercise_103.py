# תרגיל 103 | תנאים על ערכים זוגיים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 5
b = 3
c = 2
matrix = [[2, 7, 3], [6, 3, 9]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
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
# 0 5 8 3
# 1 9 15 4
# FINAL 9 15 4
# MATRIX [[3, 6, 2], [7, 4, 8]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=9, b=15, c=4, matrix=[[3, 6, 2], [7, 4, 8]]
