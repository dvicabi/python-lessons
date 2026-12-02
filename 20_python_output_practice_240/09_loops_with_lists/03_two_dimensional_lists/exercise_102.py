# תרגיל 102 | אתגר מסכם עם שלושה משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 4
b = 6
c = 1
matrix = [[9, 5, 1], [4, 1, 7], [8, 6, 4]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
        t = j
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
# 0 10 6 4
# 1 16 6 7
# 2 22 6 17
# FINAL 22 6 17
# MATRIX [[8, 6, 2], [5, 2, 8], [9, 7, 5]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=22, b=6, c=17, matrix=[[8, 6, 2], [5, 2, 8], [9, 7, 5]]
