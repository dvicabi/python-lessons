# תרגיל 69 | שימוש בתוצאות מאותה איטרציה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, pending, done.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 5
pending = 6
done = 0

i = 1
while i <= 2:
    for j in range(1, i + 2):
        v = i + 2 * j
        t = j - 1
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
    i += 1
print("FINAL", total, pending, done)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 11 8 0
# 2 20 11 0
# FINAL 20 11 0
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=20, pending=11, done=0
