# -*- coding: utf-8 -*-
# תרגיל 09 | לולאות מקוננות | גבול פנימי משתנה
# מה הפלט המדויק? חשבו לפני הרצה.
# עקבו אחרי i, j, limit, score, count בכל איטרציה פנימית.

limit = 2
score = 4
count = 0
for i in range(1, 4):
    j = 1
    while j <= limit and j <= 4:
        if (i + j + score) % 3 == 0:
            score += j
            if score > 7:
                limit -= 1
        else:
            score -= i
        if score <= 3:
            limit += 1
            count += 1
        else:
            count += j % 2
        print(i, j, limit, score, count)
        j += 1
print("FINAL", limit, score, count)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 1 2 5 1
# 1 2 2 4 1
# 2 1 3 2 2
# 2 2 3 4 2
# 2 3 3 7 3
# 3 1 3 4 4
# 3 2 3 6 4
# 3 3 2 9 5
# FINAL 2 9 5
# <<< END EXPECTED OUTPUT
