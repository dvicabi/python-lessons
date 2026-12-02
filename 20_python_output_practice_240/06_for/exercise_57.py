# תרגיל 57 | שלושה מסלולי החלטה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים value, offset, matches.
# רשמו גם את הערכים שלהם בסיום התוכנית.

value = 3
offset = 4
matches = 0

for i in range(2, 11, 2):
    v = i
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
    print(i, value, offset, matches)
print("FINAL", value, offset, matches)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 2 1 4 -1
# 4 3 4 -2
# 6 1 4 -3
# 8 3 4 -4
# 10 8 4 6
# FINAL 8 4 6
# <<< END EXPECTED OUTPUT
# ערכים סופיים: value=8, offset=4, matches=6
