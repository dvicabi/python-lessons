# תרגיל 155 | רצף של תנאים בלתי תלויים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים score, reserve, events.
# רשמו גם את הערכים שלהם בסיום התוכנית.

score = 5
reserve = 8
events = 2
numbers = [3, 8, 6, 6]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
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
        if (score + events) % 2 == 0:
            numbers[j] += 1
        else:
            numbers[j] -= 1
print("FINAL", score, reserve, events)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL -3 12 2
# LIST [3, 7, 8, 7]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: score=-3, reserve=12, events=2, numbers=[3, 7, 8, 7]
