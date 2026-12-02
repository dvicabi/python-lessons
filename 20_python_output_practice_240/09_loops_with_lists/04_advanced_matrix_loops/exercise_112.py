# תרגיל 112 | צבירה לפי שארית חלוקה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 5
b = 7
c = 1
matrix = [[1, 6, 2], [5, 2, 8], [9, 7, 5]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 4):
            v = matrix[i][j] + k
            t = k - 1
            if (a + v) % 3 == 0:
                b += v
                if b % 2 == 0:
                    c += t + 1
            else:
                b -= t + 1
            if b > a:
                a += 2
            else:
                a -= 1
            if c % 2 == 0:
                matrix[i][j] += 1
            else:
                matrix[i][j] -= 1
    print(i, a, b, c)
print("FINAL", a, b, c)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 8 8 4
# 1 17 20 6
# 2 29 32 12
# FINAL 29 32 12
# MATRIX [[-2, 9, 5], [8, 5, 11], [6, 4, 4]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=29, b=32, c=12, matrix=[[-2, 9, 5], [8, 5, 11], [6, 4, 4]]
