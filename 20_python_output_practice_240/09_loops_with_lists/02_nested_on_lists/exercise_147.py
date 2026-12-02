# תרגיל 147 | שלושה מסלולי החלטה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים value, offset, matches.
# רשמו גם את הערכים שלהם בסיום התוכנית.

value = 4
offset = 8
matches = 0
numbers = [6, 2, 9, 9]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
        if v % 5 == 0:
            value += 5
        elif v % 2 == 0:
            value -= offset
            if value < 0:
                value = -value
        else:
            offset += 1
        if (value + offset) % 2 == 0:
            matches += v
        else:
            matches -= 1
        if (value + matches) % 2 == 0:
            numbers[j] += 1
        else:
            numbers[j] -= 1
    print(i, value, offset, matches)
print("FINAL", value, offset, matches)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 14 8 22
# 1 14 10 34
# 2 19 10 33
# 3 19 10 33
# FINAL 19 10 33
# LIST [6, 3, 9, 12]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: value=19, offset=10, matches=33, numbers=[6, 3, 9, 12]
