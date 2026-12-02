# תרגיל 175 | רצף של תנאים בלתי תלויים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים score, reserve, events.
# רשמו גם את הערכים שלהם בסיום התוכנית.

score = 7
reserve = 3
events = 2
matrix = [[8, 4, 9], [3, 9, 6]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
        if v % 4 == 0 or v < 3:
            score += 3
            if score > reserve:
                events += v
        else:
            reserve += 2
        if score + reserve > 15:
            score -= reserve // 2
        if events % 2 == 0:
            reserve -= 1
        else:
            score += 2
        if score >= reserve:
            matrix[i][j] = v + events % 3
        else:
            matrix[i][j] = v - 1
print("FINAL", score, reserve, events)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 7 5 14
# MATRIX [[9, 6, 11], [5, 11, 8]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: score=7, reserve=5, events=14, matrix=[[9, 6, 11], [5, 11, 8]]
