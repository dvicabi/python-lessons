# תרגיל 174 | עדכון גבולות לפי מצב
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים upper, lower, count.
# רשמו גם את הערכים שלהם בסיום התוכנית.

upper = 6
lower = 6
count = 1
matrix = [[6, 2, 7], [1, 7, 4], [5, 3, 1]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
        if upper >= lower:
            if v % 3 == 0:
                upper -= v
            else:
                lower += v
        else:
            upper += 2
        if upper == lower:
            count += 3
        elif upper < lower:
            count += 1
            lower -= 2
        else:
            upper -= 1
        if count > 5:
            count -= 3
        if upper >= lower:
            matrix[i][j] = v + count % 3
        else:
            matrix[i][j] = v - 1
    print(i, upper, lower, count)
print("FINAL", upper, lower, count)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 2 7 4
# 1 5 7 3
# 2 5 5 4
# FINAL 5 5 4
# MATRIX [[5, 2, 6], [0, 9, 3], [5, 2, 2]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: upper=5, lower=5, count=4, matrix=[[5, 2, 6], [0, 9, 3], [5, 2, 2]]
