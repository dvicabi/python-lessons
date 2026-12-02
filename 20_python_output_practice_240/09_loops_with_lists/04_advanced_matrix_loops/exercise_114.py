# תרגיל 114 | תנאי משולב ותנאי פנימי
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 2
b = 6
c = 0
matrix = [[5, 1, 6], [9, 6, 3], [4, 2, 9]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 4):
            v = matrix[i][j] + k
            t = k - 1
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
# 0 9 9 3
# 1 11 21 7
# 2 13 30 1
# FINAL 13 30 1
# MATRIX [[6, 4, 3], [8, 5, 2], [3, 3, 8]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=13, b=30, c=1, matrix=[[6, 4, 3], [8, 5, 2], [3, 3, 8]]
