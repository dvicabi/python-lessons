# תרגיל 180 | אתגר חישוב מצב מצטבר
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים score, level, tokens.
# רשמו גם את הערכים שלהם בסיום התוכנית.

score = 5
level = 6
tokens = 1
matrix = [[9, 5, 1], [4, 1, 7], [8, 6, 4]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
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
        if score >= level:
            matrix[i][j] = v + tokens % 3
        else:
            matrix[i][j] = v - 1
    print(i, score, level, tokens)
print("FINAL", score, level, tokens)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 15 9 8
# 1 12 11 11
# 2 0 14 18
# FINAL 0 14 18
# MATRIX [[11, 5, 3], [4, 2, 9], [7, 5, 3]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: score=0, level=14, tokens=18, matrix=[[11, 5, 3], [4, 2, 9], [7, 5, 3]]
