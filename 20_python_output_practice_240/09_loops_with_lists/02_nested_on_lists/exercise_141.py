# תרגיל 141 | צבירת נקודות ועדכון סף
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים score, limit, hits.
# רשמו גם את הערכים שלהם בסיום התוכנית.

score = 5
limit = 8
hits = 0
numbers = [6, 2, 9, 9]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
        if v % 2 == 0:
            score += v
            if score >= limit:
                hits += 1
        else:
            score -= 2
        if score > limit:
            limit += 3
        else:
            limit -= 1
        if (score + hits) % 2 == 0:
            numbers[j] += 1
        else:
            numbers[j] -= 1
    print(i, score, limit, hits)
print("FINAL", score, limit, hits)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 9 9 1
# 1 5 7 1
# 2 27 10 2
# 3 27 10 2
# FINAL 27 10 2
# LIST [6, 3, 11, 10]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: score=27, limit=10, hits=2, numbers=[6, 3, 11, 10]
