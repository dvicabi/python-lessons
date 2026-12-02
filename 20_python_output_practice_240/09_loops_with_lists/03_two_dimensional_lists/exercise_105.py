# תרגיל 105 | צבירה לפי שארית חלוקה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 2
b = 7
c = 1
matrix = [[6, 2, 7], [1, 7, 4]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
        t = j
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
# 0 5 5 3
# 1 5 1 4
# FINAL 5 1 4
# MATRIX [[5, 1, 6], [2, 8, 5]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=5, b=1, c=4, matrix=[[5, 1, 6], [2, 8, 5]]
