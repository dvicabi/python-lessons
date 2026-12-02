# תרגיל 69 | שימוש בתוצאות מאותה איטרציה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, pending, done.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 8
pending = 4
done = 0

for i in range(2, 11, 2):
    v = i
    t = i - 1
    if (total + t) % 2 == 0:
        pending += v
        if pending > 8:
            pending -= 4
            done += 1
    else:
        total += 3
    if pending >= total:
        done += 2
        total += 1
    elif done > 2:
        total -= done
    else:
        pending += 1
    if total < 0:
        total = 0
    print(i, total, pending, done)
print("FINAL", total, pending, done)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 2 11 5 0
# 4 11 6 1
# 6 11 9 2
# 8 12 13 5
# 10 10 13 5
# FINAL 10 13 5
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=10, pending=13, done=5
