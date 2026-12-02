# תרגיל 51 | צבירת נקודות ועדכון סף
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים score, limit, hits.
# רשמו גם את הערכים שלהם בסיום התוכנית.

score = 2
limit = 3
hits = 0

i = 1
while i <= 6:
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
    i += 1
print("FINAL", score, limit, hits)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 0 2 0
# 2 2 1 1
# 3 0 0 1
# 4 4 3 2
# 5 2 2 2
# 6 8 5 3
# FINAL 8 5 3
# <<< END EXPECTED OUTPUT
# ערכים סופיים: score=8, limit=5, hits=3
