# תרגיל 187 | שלושה מסלולי החלטה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים value, offset, matches.
# רשמו גם את הערכים שלהם בסיום התוכנית.

value = 8
offset = 4
matches = 0
matrix = [[2, 7, 3], [6, 3, 9]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 3):
            v = matrix[i][j] + k
            if v % 5 == 0:
                value += 5
            elif v % 2 == 0:
                value -= offset
                if value < 0:
                    value = -value
            else:
                offset += 1
            if (value + offset) % 2 == 0:
                matches += v
            else:
                matches -= 1
            if (value + offset) % 2 == 0:
                matrix[i][j] += 1
            else:
                matrix[i][j] -= 1
    print(i, value, offset, matches)
print("FINAL", value, offset, matches)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 5 6 7
# 1 2 8 33
# FINAL 2 8 33
# MATRIX [[2, 7, 1], [6, 1, 11]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: value=2, offset=8, matches=33, matrix=[[2, 7, 1], [6, 1, 11]]
