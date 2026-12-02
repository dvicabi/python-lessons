# תרגיל 69 | שימוש בתוצאות מאותה איטרציה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, pending, done.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 6
pending = 3
done = 0

i = 1
while i <= 8:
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
    if done % 2 == 0:
        i += 2
    else:
        i += 1
print("FINAL", total, pending, done)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 6 5 0
# 3 7 8 2
# 5 10 9 2
# 7 11 12 5
# 8 12 16 8
# FINAL 12 16 8
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=12, pending=16, done=8
