# תרגיל 194 | עדכון גבולות לפי מצב
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים upper, lower, count.
# רשמו גם את הערכים שלהם בסיום התוכנית.

upper = 8
lower = 7
count = 1
matrix = [[7, 3, 8], [2, 8, 5], [6, 4, 2]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 4):
            v = matrix[i][j] + k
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
            if (upper + lower) % 2 == 0:
                matrix[i][j] += 1
            else:
                matrix[i][j] -= 1
    print(i, upper, lower, count)
print("FINAL", upper, lower, count)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 17 28 4
# 1 14 22 3
# 2 21 24 4
# FINAL 21 24 4
# MATRIX [[6, 6, 9], [-1, 11, 8], [7, 3, 1]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: upper=21, lower=24, count=4, matrix=[[6, 6, 9], [-1, 11, 8], [7, 3, 1]]
