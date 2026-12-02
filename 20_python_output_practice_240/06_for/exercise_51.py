# תרגיל 51 | צבירת נקודות ועדכון סף
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים score, limit, hits.
# רשמו גם את הערכים שלהם בסיום התוכנית.

score = 4
limit = 4
hits = 0

for i in range(1, 7):
    v = i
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
    print(i, score, limit, hits)
print("FINAL", score, limit, hits)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 2 3 0
# 2 4 6 1
# 3 2 5 1
# 4 6 8 2
# 5 4 7 2
# 6 10 10 3
# FINAL 10 10 3
# <<< END EXPECTED OUTPUT
# ערכים סופיים: score=10, limit=10, hits=3
