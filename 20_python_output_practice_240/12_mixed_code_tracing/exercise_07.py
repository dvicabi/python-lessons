# -*- coding: utf-8 -*-
# תרגיל 07 | לולאות | סריקה לאחור עם תנאים
# מה הפלט המדויק? חשבו לפני הרצה.
# עקבו אחרי i, credit, cost, count. שימו לב לערכים אחרי כל תנאי.

credit = 9
cost = 2
count = 0
for i in range(9, 0, -2):
    if i + cost > credit:
        cost += i % 4
        if cost % 2 == 0:
            credit += 3
    else:
        credit -= i
        count += 1
    if credit - cost >= 4:
        cost += 2
    else:
        credit += i // 2
    if (credit + cost) % 5 == 0:
        count += 2
    print(i, credit, cost, count)
print("FINAL", credit, cost, count)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 9 9 5 0
# 7 12 10 0
# 5 14 11 2
# 3 12 11 3
# 1 11 11 4
# FINAL 11 11 4
# <<< END EXPECTED OUTPUT
