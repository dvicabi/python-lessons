# תרגיל 115 | חלוקה למקרים ועדכון מצטבר
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 3
b = 3
c = 1
matrix = [[7, 3, 8], [2, 8, 5]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 3):
            v = matrix[i][j] + k
            t = k - 1
            if v % 3 == 0:
                a += b
                if a > 10:
                    a //= 2
            elif v % 2 == 0:
                b += t + 1
            else:
                c += v
            if (a + b) % 2 == 0:
                c += 2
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
# 0 8 6 7
# 1 6 2 11
# FINAL 6 2 11
# MATRIX [[5, 1, 6], [0, 6, 3]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=6, b=2, c=11, matrix=[[5, 1, 6], [0, 6, 3]]
