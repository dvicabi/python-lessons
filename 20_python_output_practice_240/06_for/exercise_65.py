# תרגיל 65 | רצף של תנאים בלתי תלויים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים score, reserve, events.
# רשמו גם את הערכים שלהם בסיום התוכנית.

score = 4
reserve = 4
events = 2

for i in range(2, 11, 2):
    v = i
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
print("FINAL", score, reserve, events)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 10 3 16
# <<< END EXPECTED OUTPUT
# ערכים סופיים: score=10, reserve=3, events=16
