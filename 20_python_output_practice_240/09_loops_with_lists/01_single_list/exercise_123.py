# תרגיל 123 | שארית חלוקה ושינוי קצב
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, step, count.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 5
step = 7
count = 2
numbers = [2, 7, 5, 5, 7]

for i in range(len(numbers)):
    v = numbers[i]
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
    if total % 2 == 0:
        numbers[i] += count % 4
    else:
        numbers[i] -= 1
print("FINAL", total, step, count)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL -14 9 2
# LIST [4, 9, 7, 7, 9]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=-14, step=9, count=2, numbers=[4, 9, 7, 7, 9]
