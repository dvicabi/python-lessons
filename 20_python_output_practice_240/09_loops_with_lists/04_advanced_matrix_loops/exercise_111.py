# תרגיל 111 | השוואה בין משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 4
b = 5
c = 0
matrix = [[8, 4, 9], [3, 9, 6]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 3):
            v = matrix[i][j] + k
            t = k - 1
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
# 0 9 8 26
# 1 12 8 49
# FINAL 12 8 49
# MATRIX [[8, 6, 11], [5, 11, 6]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=12, b=8, c=49, matrix=[[8, 6, 11], [5, 11, 6]]
