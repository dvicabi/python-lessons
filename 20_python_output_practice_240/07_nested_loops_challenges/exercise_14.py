# תרגיל 14 | העברה בין שני מונים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים left, right, moves.
# רשמו גם את הערכים שלהם בסיום התוכנית.

left = 7
right = 8
moves = 1

for i in range(1, 4):
    j = 1
    while j <= i + 1:
        v = i * j
        if left < right:
            left += v
            if left % 3 == 0:
                right -= 2
        else:
            right += v
        if left - right >= 2:
            moves += 1
            left -= 1
        elif left == right:
            moves += 2
        else:
            moves -= 1
        j += 1
    print(i, left, right, moves)
print("FINAL", left, right, moves)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 8 10 2
# 2 15 14 4
# 3 31 24 4
# FINAL 31 24 4
# <<< END EXPECTED OUTPUT
# ערכים סופיים: left=31, right=24, moves=4
