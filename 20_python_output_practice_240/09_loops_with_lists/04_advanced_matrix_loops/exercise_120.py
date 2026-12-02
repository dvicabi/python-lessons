# תרגיל 120 | תנאים על ערכים זוגיים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 3
b = 3
c = 0
matrix = [[8, 4, 9], [3, 9, 6], [7, 5, 3]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 4):
            v = matrix[i][j] + k
            t = k - 1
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
            if c % 2 == 0:
                matrix[i][j] += 1
            else:
                matrix[i][j] -= 1
print("FINAL", a, b, c)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 142 67 16
# MATRIX [[11, 7, 10], [4, 8, 3], [8, 4, 4]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=142, b=67, c=16, matrix=[[11, 7, 10], [4, 8, 3], [8, 4, 4]]
