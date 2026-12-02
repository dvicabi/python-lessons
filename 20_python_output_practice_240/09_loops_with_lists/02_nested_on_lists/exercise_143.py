# תרגיל 143 | שארית חלוקה ושינוי קצב
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, step, count.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 7
step = 8
count = 2
numbers = [3, 8, 6, 6]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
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
        if (total + count) % 2 == 0:
            numbers[j] += 1
        else:
            numbers[j] -= 1
print("FINAL", total, step, count)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL -16 14 2
# LIST [3, 7, 6, 5]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=-16, step=14, count=2, numbers=[3, 7, 6, 5]
