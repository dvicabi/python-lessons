# תרגיל 27 | רצף של תנאים בלתי תלויים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים score, reserve, events.
# רשמו גם את הערכים שלהם בסיום התוכנית.

score = 6
reserve = 5
events = 2

for i in range(1, 3):
    for j in range(1, 3):
        for k in range(1, j + 2):
            v = i + j + k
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
# FINAL 3 9 14
# <<< END EXPECTED OUTPUT
# ערכים סופיים: score=3, reserve=9, events=14
