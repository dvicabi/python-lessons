# תרגיל 106 | השפעת שינוי על התנאי הבא
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים a, b, c.
# רשמו גם את הערכים שלהם בסיום התוכנית.

a = 3
b = 4
c = 2
matrix = [[8, 4, 9], [3, 9, 6], [7, 5, 3]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
        t = j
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
        if a > b:
            matrix[i][j] = v + 1
        else:
            matrix[i][j] = v - 1
print("FINAL", a, b, c)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 16 19 10
# MATRIX [[7, 3, 8], [2, 8, 5], [6, 4, 2]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: a=16, b=19, c=10, matrix=[[7, 3, 8], [2, 8, 5], [6, 4, 2]]
