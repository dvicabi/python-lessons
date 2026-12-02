# תרגיל 135 | רצף של תנאים בלתי תלויים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים score, reserve, events.
# רשמו גם את הערכים שלהם בסיום התוכנית.

score = 3
reserve = 7
events = 2
numbers = [2, 7, 5, 5, 7]

for i in range(len(numbers)):
    v = numbers[i]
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
    if score % 2 == 0:
        numbers[i] += events % 4
    else:
        numbers[i] -= 1
print("FINAL", score, reserve, events)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 1 10 2
# LIST [4, 9, 7, 4, 6]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: score=1, reserve=10, events=2, numbers=[4, 9, 7, 4, 6]
