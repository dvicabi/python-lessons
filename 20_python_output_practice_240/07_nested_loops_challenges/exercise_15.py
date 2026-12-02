# תרגיל 15 | שארית חלוקה ושינוי קצב
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, step, count.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 8
step = 5
count = 2

for i in range(1, 3):
    j = 1
    while j <= i + 1:
        v = i * j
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
        j += 1
print("FINAL", total, step, count)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 12 13 2
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=12, step=13, count=2
