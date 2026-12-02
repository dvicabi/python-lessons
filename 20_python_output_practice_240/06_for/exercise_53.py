# תרגיל 53 | שארית חלוקה ושינוי קצב
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, step, count.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 6
step = 4
count = 2

for i in range(2, 11, 2):
    v = i
    if (v + total) % 4 == 0:
        total += step
        if step % 2 == 0:
            count += 2
        else:
            count += 1
    elif v % 2 == 0:
        step += 2
    else:
        total -= v
    if count > 2:
        step = step % 5 + 1
    else:
        total += 1
print("FINAL", total, step, count)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 13 5 5
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=13, step=5, count=5
