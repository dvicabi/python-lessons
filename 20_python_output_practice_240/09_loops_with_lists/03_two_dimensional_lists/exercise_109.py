# תרגיל 109 | שילוב תנאים לוגיים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 6
b = 5
c = 2
matrix = [[5, 1, 6], [9, 6, 3]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
        t = j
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
        if a > b:
            matrix[i][j] = v + 1
        else:
            matrix[i][j] = v - 1
print("FINAL", a, b, c)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 16 12 3
# MATRIX [[4, 0, 7], [10, 7, 4]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=16, b=12, c=3, matrix=[[4, 0, 7], [10, 7, 4]]
