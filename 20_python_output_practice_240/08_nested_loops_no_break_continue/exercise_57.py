# תרגיל 57 | שלושה מסלולי החלטה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים value, offset, matches.
# רשמו גם את הערכים שלהם בסיום התוכנית.

value = 7
offset = 6
matches = 0

i = 1
while i <= 2:
    for j in range(1, i + 2):
        v = i + 2 * j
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
    i += 1
print("FINAL", value, offset, matches)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 12 7 2
# 2 5 7 13
# FINAL 5 7 13
# <<< END EXPECTED OUTPUT
# ערכים סופיים: value=5, offset=7, matches=13
