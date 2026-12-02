# תרגיל 70 | אתגר חישוב מצב מצטבר
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים score, level, tokens.
# רשמו גם את הערכים שלהם בסיום התוכנית.

score = 7
level = 6
tokens = 1

i = 2
while i <= 9:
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
    if score >= level:
        i += 1
    else:
        i += 3
print("FINAL", score, level, tokens)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 2 6 6 1
# 3 5 6 1
# 6 4 6 1
# 9 3 6 3
# FINAL 3 6 3
# <<< END EXPECTED OUTPUT
# ערכים סופיים: score=3, level=6, tokens=3
