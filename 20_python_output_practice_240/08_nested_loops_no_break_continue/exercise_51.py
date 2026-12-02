# תרגיל 51 | צבירת נקודות ועדכון סף
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים score, limit, hits.
# רשמו גם את הערכים שלהם בסיום התוכנית.

score = 8
limit = 6
hits = 0

i = 1
while i <= 2:
    for j in range(1, i + 2):
        v = i + 2 * j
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
# 1 4 4 0
# 2 22 13 3
# FINAL 22 13 3
# <<< END EXPECTED OUTPUT
# ערכים סופיים: score=22, limit=13, hits=3
