# תרגיל 13 | צבירת נקודות ועדכון סף
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים score, limit, hits.
# רשמו גם את הערכים שלהם בסיום התוכנית.

score = 6
limit = 5
hits = 0

for i in range(1, 3):
    j = 1
    while j <= i + 1:
        v = i * j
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
        j += 1
    print(i, score, limit, hits)
print("FINAL", score, limit, hits)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 6 7 1
# 2 18 16 4
# FINAL 18 16 4
# <<< END EXPECTED OUTPUT
# ערכים סופיים: score=18, limit=16, hits=4
