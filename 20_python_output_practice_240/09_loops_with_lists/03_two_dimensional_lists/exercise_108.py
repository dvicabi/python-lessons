# תרגיל 108 | חלוקה למקרים ועדכון מצטבר
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 5
b = 3
c = 1
matrix = [[3, 8, 4], [7, 4, 1], [2, 9, 7]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
        t = j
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
        if a > b:
            matrix[i][j] = v + 1
        else:
            matrix[i][j] = v - 1
print("FINAL", a, b, c)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 8 8 28
# MATRIX [[4, 9, 5], [8, 3, 0], [1, 8, 6]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=8, b=8, c=28, matrix=[[4, 9, 5], [8, 3, 0], [1, 8, 6]]
