# תרגיל 65 | רצף של תנאים בלתי תלויים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים score, reserve, events.
# רשמו גם את הערכים שלהם בסיום התוכנית.

score = 8
reserve = 6
events = 2

i = 1
while i <= 2:
    for j in range(1, i + 2):
        v = i + 2 * j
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
    i += 1
print("FINAL", score, reserve, events)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 6 7 2
# <<< END EXPECTED OUTPUT
# ערכים סופיים: score=6, reserve=7, events=2
