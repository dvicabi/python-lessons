# תרגיל 116 | שילוב תנאים לוגיים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 4
b = 5
c = 2
matrix = [[9, 5, 1], [4, 1, 7], [8, 6, 4]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 4):
            v = matrix[i][j] + k
            t = k - 1
            if v >= 4 and a <= b:
                a += v
                if a % 2 == 0:
                    c += 1
            else:
                b += 2
            if c % 2 == 0:
                b -= t + 1
            else:
                a += 1
            if c % 2 == 0:
                matrix[i][j] += 1
            else:
                matrix[i][j] -= 1
print("FINAL", a, b, c)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 30 22 4
# MATRIX [[6, 2, -2], [3, 4, 10], [11, 9, 7]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=30, b=22, c=4, matrix=[[6, 2, -2], [3, 4, 10], [11, 9, 7]]
