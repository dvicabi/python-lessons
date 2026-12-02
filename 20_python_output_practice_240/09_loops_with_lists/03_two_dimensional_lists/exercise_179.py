# תרגיל 179 | שימוש בתוצאות מאותה איטרציה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, pending, done.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 4
pending = 3
done = 0
matrix = [[7, 3, 8], [2, 8, 5]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
        t = j
        if (total + t) % 2 == 0:
            pending += v
            if pending > 8:
                pending -= 4
                done += 1
        else:
            total += 3
        if pending >= total:
            done += 2
            total += 1
        elif done > 2:
            total -= done
        else:
            pending += 1
        if total < 0:
            total = 0
        if total >= pending:
            matrix[i][j] = v + done % 3
        else:
            matrix[i][j] = v - 1
    print(i, total, pending, done)
print("FINAL", total, pending, done)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 7 9 9
# 1 3 14 15
# FINAL 3 14 15
# MATRIX [[6, 3, 7], [1, 7, 4]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=3, pending=14, done=15, matrix=[[6, 3, 7], [1, 7, 4]]
