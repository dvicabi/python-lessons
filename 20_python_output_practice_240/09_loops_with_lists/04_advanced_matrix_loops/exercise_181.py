# תרגיל 181 | צבירת נקודות ועדכון סף
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים score, limit, hits.
# רשמו גם את הערכים שלהם בסיום התוכנית.

score = 2
limit = 4
hits = 0
matrix = [[8, 4, 9], [3, 9, 6]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 3):
            v = matrix[i][j] + k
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
            if (score + limit) % 2 == 0:
                matrix[i][j] += 1
            else:
                matrix[i][j] -= 1
    print(i, score, limit, hits)
print("FINAL", score, limit, hits)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 14 6 2
# 1 38 24 6
# FINAL 38 24 6
# MATRIX [[8, 4, 9], [3, 9, 6]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: score=38, limit=24, hits=6, matrix=[[8, 4, 9], [3, 9, 6]]
