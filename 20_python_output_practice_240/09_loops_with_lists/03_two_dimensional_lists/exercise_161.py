# תרגיל 161 | צבירת נקודות ועדכון סף
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים score, limit, hits.
# רשמו גם את הערכים שלהם בסיום התוכנית.

score = 7
limit = 3
hits = 0
matrix = [[7, 3, 8], [2, 8, 5]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
        if v % 2 == 0:
            score += v
            if score >= limit:
                hits += 1
        else:
            score -= 2
        if score > limit:
            limit += 3
        else:
            limit -= 1
        if score >= limit:
            matrix[i][j] = v + hits % 3
        else:
            matrix[i][j] = v - 1
    print(i, score, limit, hits)
print("FINAL", score, limit, hits)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 11 8 1
# 1 19 17 3
# FINAL 19 17 3
# MATRIX [[6, 2, 9], [4, 8, 5]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: score=19, limit=17, hits=3, matrix=[[6, 2, 9], [4, 8, 5]]
