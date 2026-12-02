# תרגיל 19 | שלושה מסלולי החלטה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים value, offset, matches.
# רשמו גם את הערכים שלהם בסיום התוכנית.

value = 5
offset = 5
matches = 0

for i in range(1, 3):
    j = 1
    while j <= i + 1:
        v = i * j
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
        j += 1
    print(i, value, offset, matches)
print("FINAL", value, offset, matches)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 1 6 -2
# 2 5 6 -5
# FINAL 5 6 -5
# <<< END EXPECTED OUTPUT
# ערכים סופיים: value=5, offset=6, matches=-5
