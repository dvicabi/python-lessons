# תרגיל 65 | רצף של תנאים בלתי תלויים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים score, reserve, events.
# רשמו גם את הערכים שלהם בסיום התוכנית.

score = 2
reserve = 3
events = 2

i = 1
while i <= 8:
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
    if events % 2 == 0:
        i += 2
    else:
        i += 1
print("FINAL", score, reserve, events)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 9 11 17
# <<< END EXPECTED OUTPUT
# ערכים סופיים: score=9, reserve=11, events=17
