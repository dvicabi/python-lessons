# -*- coding: utf-8 -*-
# תרגיל 12 | רשימות | פעולות על רשימה לאורך הלולאה
# מה הפלט המדויק? חשבו לפני הרצה.
# עקבו אחרי i, item, total, values בכל איטרציה.

values = [6, 1, 4, 3]
total = 0
for i in range(4):
    item = values.pop(0)
    if (item + total) % 2 == 0:
        values.append(item + i)
        if item > 3:
            total += item // 2
    else:
        values.insert(1, item - 1)
        total -= item % 3
    if values[-1] > total + 3:
        values[-1] -= 2
    else:
        total += 1
    print(i, item, total, values)
print("FINAL", total, values)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 6 4 [1, 4, 3, 6]
# 1 1 4 [4, 0, 3, 6]
# 2 4 7 [0, 3, 6, 6]
# 3 0 8 [3, -1, 6, 6]
# FINAL 8 [3, -1, 6, 6]
# <<< END EXPECTED OUTPUT
