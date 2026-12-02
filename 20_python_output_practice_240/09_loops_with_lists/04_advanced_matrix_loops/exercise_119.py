# תרגיל 119 | אתגר מסכם עם שלושה משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 2
b = 6
c = 2
matrix = [[6, 2, 7], [1, 7, 4]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 3):
            v = matrix[i][j] + k
            t = k - 1
            if (a + b + v) % 3 == 0:
                c += v
            else:
                c += 1
            if c > a:
                if c % 2 == 0:
                    a += 2
                    b -= 1
                else:
                    b += v
            elif a == c:
                a -= 1
            else:
                a += t + 1
            if c % 2 == 0:
                matrix[i][j] += 1
            else:
                matrix[i][j] -= 1
print("FINAL", a, b, c)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 12 48 37
# MATRIX [[6, 2, 5], [1, 7, 4]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=12, b=48, c=37, matrix=[[6, 2, 5], [1, 7, 4]]
