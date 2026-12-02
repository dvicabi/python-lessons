# תרגיל 53 | שארית חלוקה ושינוי קצב
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, step, count.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 4
step = 3
count = 2

i = 1
while i <= 8:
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
    if count % 2 == 0:
        i += 2
    else:
        i += 1
print("FINAL", total, step, count)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL -8 3 2
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=-8, step=3, count=2
