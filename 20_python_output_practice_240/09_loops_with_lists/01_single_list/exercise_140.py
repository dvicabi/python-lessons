# תרגיל 140 | אתגר חישוב מצב מצטבר
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים score, level, tokens.
# רשמו גם את הערכים שלהם בסיום התוכנית.

score = 8
level = 4
tokens = 1
numbers = [8, 4, 2, 2, 4, 8]

i = 0
while i < len(numbers):
    v = numbers[i]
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
    if level > tokens:
        numbers[i] = v + 2
    else:
        numbers[i] = v - 2
    print(i, score, level, tokens)
    i += 1
print("FINAL", score, level, tokens)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 21 6 2
# 1 17 7 3
# 2 13 8 6
# 3 9 9 9
# 4 5 10 12
# 5 1 11 15
# FINAL 1 11 15
# LIST [10, 6, 4, 0, 2, 6]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: score=1, level=11, tokens=15, numbers=[10, 6, 4, 0, 2, 6]
