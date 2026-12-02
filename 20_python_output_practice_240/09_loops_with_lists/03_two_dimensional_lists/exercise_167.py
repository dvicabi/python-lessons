# תרגיל 167 | שלושה מסלולי החלטה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים value, offset, matches.
# רשמו גם את הערכים שלהם בסיום התוכנית.

value = 6
offset = 3
matches = 0
matrix = [[1, 6, 2], [5, 2, 8]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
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
        if value >= offset:
            matrix[i][j] = v + matches % 3
        else:
            matrix[i][j] = v - 1
    print(i, value, offset, matches)
print("FINAL", value, offset, matches)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 2 4 9
# 1 1 4 6
# FINAL 1 4 6
# MATRIX [[2, 5, 1], [7, 1, 7]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: value=1, offset=4, matches=6, matrix=[[2, 5, 1], [7, 1, 7]]
