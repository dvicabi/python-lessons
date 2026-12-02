# תרגיל 31 | שימוש בתוצאות מאותה איטרציה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, pending, done.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 3
pending = 5
done = 0

for i in range(1, 3):
    for j in range(1, 3):
        for k in range(1, j + 2):
            v = i + j + k
            t = k - 1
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
# 1 18 10 0
# 2 30 15 1
# FINAL 30 15 1
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=30, pending=15, done=1
