# תרגיל 121 | צבירת נקודות ועדכון סף
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים score, limit, hits.
# רשמו גם את הערכים שלהם בסיום התוכנית.

score = 3
limit = 7
hits = 0
numbers = [5, 1, 8, 8, 1]

for i in range(len(numbers)):
    v = numbers[i]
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
    if score % 2 == 0:
        numbers[i] += hits % 4
    else:
        numbers[i] -= 1
    print(i, score, limit, hits)
print("FINAL", score, limit, hits)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 1 6 0
# 1 -1 5 0
# 2 7 8 1
# 3 15 11 2
# 4 13 14 2
# FINAL 13 14 2
# LIST [4, 0, 7, 7, 0]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: score=13, limit=14, hits=2, numbers=[4, 0, 7, 7, 0]
