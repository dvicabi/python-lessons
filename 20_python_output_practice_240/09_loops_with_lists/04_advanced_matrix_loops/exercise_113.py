# תרגיל 113 | השפעת שינוי על התנאי הבא
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 6
b = 4
c = 2
matrix = [[3, 8, 4], [7, 4, 1]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 3):
            v = matrix[i][j] + k
            t = k - 1
            if v % 2 != 0:
                c += 1
                if c % 2 == 0:
                    a += v
                else:
                    b += v
            if a > b:
                a -= 2
            elif a == b:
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
# 0 16 16 10
# 1 19 19 18
# FINAL 19 19 18
# MATRIX [[5, 8, 4], [9, 4, 3]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=19, b=19, c=18, matrix=[[5, 8, 4], [9, 4, 3]]
