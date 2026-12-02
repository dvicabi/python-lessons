# תרגיל 200 | אתגר חישוב מצב מצטבר
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים score, level, tokens.
# רשמו גם את הערכים שלהם בסיום התוכנית.

score = 7
level = 7
tokens = 1
matrix = [[1, 6, 2], [5, 2, 8], [9, 7, 5]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 4):
            v = matrix[i][j] + k
            if (v + score + level) % 4 == 0:
                score += v * 2
                if score % 3 == 0:
                    level += 2
                    if level > 7:
                        tokens += level // 2
            else:
                level += 1
                score -= 1
            if score + tokens > 12:
                score -= 3
                tokens += 1
            elif level % 2 == 0:
                tokens += v % 4
            else:
                level -= 1
            if (score + level + tokens) % 5 == 0:
                tokens += 2
            if (score + level) % 2 == 0:
                matrix[i][j] += 1
            else:
                matrix[i][j] -= 1
    print(i, score, level, tokens)
print("FINAL", score, level, tokens)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 -9 14 22
# 1 -18 22 48
# 2 -41 32 86
# FINAL -41 32 86
# MATRIX [[0, 7, 1], [6, 1, 9], [8, 8, 4]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: score=-41, level=32, tokens=86, matrix=[[0, 7, 1], [6, 1, 9], [8, 8, 4]]
