# -*- coding: utf-8 -*-
# תרגיל 08 | לולאות | ערך קודם מול ערך נוכחי
# מה הפלט המדויק? חשבו לפני הרצה.
# עקבו אחרי i, prev, current, hits, balance בכל סיבוב.

prev = 2
current = 5
hits = 0
balance = 1
for i in range(1, 7):
    old = current
    if (prev + i) % 2 == 0:
        current += i
        if current > balance + 4:
            hits += 1
    else:
        current -= prev % 3
    if current > old:
        balance += current - old
    elif current == old:
        hits -= 1
    else:
        balance -= 2
    prev = old
    print(i, prev, current, hits, balance)
print("FINAL", prev, current, hits, balance)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 5 3 0 -1
# 2 3 1 0 -3
# 3 1 4 1 0
# 4 4 3 1 -2
# 5 3 2 1 -4
# 6 2 2 0 -4
# FINAL 2 2 0 -4
# <<< END EXPECTED OUTPUT
