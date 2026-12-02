# תרגיל 57 | שלושה מסלולי החלטה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים value, offset, matches.
# רשמו גם את הערכים שלהם בסיום התוכנית.

value = 8
offset = 3
matches = 0

i = 1
while i <= 8:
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
    if matches % 2 == 0:
        i += 2
    else:
        i += 1
print("FINAL", value, offset, matches)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 8 4 1
# 2 4 4 3
# 3 4 5 2
# 5 9 5 7
# 6 4 5 6
# 8 1 5 14
# FINAL 1 5 14
# <<< END EXPECTED OUTPUT
# ערכים סופיים: value=1, offset=5, matches=14
