# תרגיל 52 | העברה בין שני מונים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים left, right, moves.
# רשמו גם את הערכים שלהם בסיום התוכנית.

left = 3
right = 6
moves = 1

i = 2
while i <= 7:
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
    i += 2
print("FINAL", left, right, moves)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 2 5 6 0
# 4 8 4 1
# 6 8 10 0
# FINAL 8 10 0
# <<< END EXPECTED OUTPUT
# ערכים סופיים: left=8, right=10, moves=0
