# תרגיל 32 | אתגר חישוב מצב מצטבר
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים score, level, tokens.
# רשמו גם את הערכים שלהם בסיום התוכנית.

score = 4
level = 8
tokens = 1

for i in range(1, 4):
    for j in range(1, 3):
        for k in range(1, j + 2):
            v = i + j + k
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
    print(i, score, level, tokens)
print("FINAL", score, level, tokens)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 -1 8 5
# 2 -6 8 9
# 3 -11 8 15
# FINAL -11 8 15
# <<< END EXPECTED OUTPUT
# ערכים סופיים: score=-11, level=8, tokens=15
