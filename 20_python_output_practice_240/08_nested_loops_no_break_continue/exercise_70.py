# תרגיל 70 | אתגר חישוב מצב מצטבר
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים score, level, tokens.
# רשמו גם את הערכים שלהם בסיום התוכנית.

score = 6
level = 3
tokens = 1

i = 1
while i <= 3:
    j = 1
    while j <= 2:
        for k in range(1, j + 2):
            v = i * j + k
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
        j += 1
    print(i, score, level, tokens)
    i += 1
print("FINAL", score, level, tokens)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 5 4 8
# 2 29 7 15
# 3 18 11 28
# FINAL 18 11 28
# <<< END EXPECTED OUTPUT
# ערכים סופיים: score=18, level=11, tokens=28
