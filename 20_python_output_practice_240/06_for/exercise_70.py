# תרגיל 70 | אתגר חישוב מצב מצטבר
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים score, level, tokens.
# רשמו גם את הערכים שלהם בסיום התוכנית.

score = 2
level = 7
tokens = 1

for i in range(9, 0, -2):
    v = i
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
# 9 1 8 2
# 7 12 10 10
# 5 8 11 13
# 3 4 12 16
# 1 0 13 19
# FINAL 0 13 19
# <<< END EXPECTED OUTPUT
# ערכים סופיים: score=0, level=13, tokens=19
