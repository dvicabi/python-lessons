# תרגיל 127 | שלושה מסלולי החלטה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים value, offset, matches.
# רשמו גם את הערכים שלהם בסיום התוכנית.

value = 2
offset = 7
matches = 0
numbers = [5, 1, 8, 8, 1]

for i in range(len(numbers)):
    v = numbers[i]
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
    if value % 2 == 0:
        numbers[i] += matches % 4
    else:
        numbers[i] -= 1
    print(i, value, offset, matches)
print("FINAL", value, offset, matches)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 7 7 5
# 1 7 8 4
# 2 1 8 3
# 3 7 8 2
# 4 7 9 3
# FINAL 7 9 3
# LIST [4, 0, 7, 7, 0]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: value=7, offset=9, matches=3, numbers=[4, 0, 7, 7, 0]
