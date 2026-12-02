# תרגיל 154 | עדכון גבולות לפי מצב
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים upper, lower, count.
# רשמו גם את הערכים שלהם בסיום התוכנית.

upper = 4
lower = 5
count = 1
numbers = [9, 5, 3, 3]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
        if upper >= lower:
            if v % 3 == 0:
                upper -= v
            else:
                lower += v
        else:
            upper += 2
        if upper == lower:
            count += 3
        elif upper < lower:
            count += 1
            lower -= 2
        else:
            upper -= 1
        if count > 5:
            count -= 3
        if (upper + count) % 2 == 0:
            numbers[j] += 1
        else:
            numbers[j] -= 1
    print(i, upper, lower, count)
print("FINAL", upper, lower, count)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 -5 1 3
# 1 -1 -1 4
# 2 -1 1 5
# 3 -1 1 5
# FINAL -1 1 5
# LIST [9, 6, 1, 4]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: upper=-1, lower=1, count=5, numbers=[9, 6, 1, 4]
