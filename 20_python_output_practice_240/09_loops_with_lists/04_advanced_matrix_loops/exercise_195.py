# תרגיל 195 | רצף של תנאים בלתי תלויים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים score, reserve, events.
# רשמו גם את הערכים שלהם בסיום התוכנית.

score = 2
reserve = 4
events = 2
matrix = [[9, 5, 1], [4, 1, 7]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 3):
            v = matrix[i][j] + k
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
            if (score + reserve) % 2 == 0:
                matrix[i][j] += 1
            else:
                matrix[i][j] -= 1
print("FINAL", score, reserve, events)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 7 6 18
# MATRIX [[9, 5, 3], [4, 1, 7]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: score=7, reserve=6, events=18, matrix=[[9, 5, 3], [4, 1, 7]]
