# תרגיל 53 | שארית חלוקה ושינוי קצב
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, step, count.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 3
step = 6
count = 2

i = 1
while i <= 2:
    for j in range(1, i + 2):
        v = i + 2 * j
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
    i += 1
print("FINAL", total, step, count)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 6 2 4
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=6, step=2, count=4
