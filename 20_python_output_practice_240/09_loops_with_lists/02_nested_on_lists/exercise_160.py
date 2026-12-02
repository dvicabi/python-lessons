# תרגיל 160 | אתגר חישוב מצב מצטבר
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים score, level, tokens.
# רשמו גם את הערכים שלהם בסיום התוכנית.

score = 3
level = 5
tokens = 1
numbers = [9, 5, 3, 3]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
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
        if (score + tokens) % 2 == 0:
            numbers[j] += 1
        else:
            numbers[j] -= 1
    print(i, score, level, tokens)
print("FINAL", score, level, tokens)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 19 7 5
# 1 24 8 7
# 2 20 9 8
# 3 20 9 8
# FINAL 20 9 8
# LIST [9, 4, 3, 4]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: score=20, level=9, tokens=8, numbers=[9, 4, 3, 4]
