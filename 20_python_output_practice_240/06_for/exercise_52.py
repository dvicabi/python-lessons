# תרגיל 52 | העברה בין שני מונים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים left, right, moves.
# רשמו גם את הערכים שלהם בסיום התוכנית.

left = 5
right = 7
moves = 1

for i in range(7, 0, -1):
    v = i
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
    print(i, left, right, moves)
print("FINAL", left, right, moves)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 7 11 5 2
# 6 11 11 4
# 5 11 16 3
# 4 15 14 2
# 3 15 17 1
# 2 17 17 3
# 1 17 18 2
# FINAL 17 18 2
# <<< END EXPECTED OUTPUT
# ערכים סופיים: left=17, right=18, moves=2
