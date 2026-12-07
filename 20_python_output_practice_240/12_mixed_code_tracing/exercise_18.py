# -*- coding: utf-8 -*-
# תרגיל 18 | מחלקות וירושה | מצב משותף ודריסת מתודה
# מה הפלט המדויק? חשבו לפני הרצה.
# הכינו טבלת מעקב נפרדת לכל אובייקט וגם למאפיין המחלקה.

class Meter:
    changes = 0

    def __init__(self, value):
        self.value = value

    def update(self, amount):
        self.value += amount
        Meter.changes += 1
        return self.value

class LimitedMeter(Meter):
    def update(self, amount):
        if self.value + amount > 7:
            amount = 7 - self.value
        return super().update(amount)

a = Meter(2)
b = LimitedMeter(4)
c = b
for i in range(1, 4):
    print(i, a.update(i), c.update(i * 2), Meter.changes)
b.update(-3)
print("FINAL", a.value, b.value, c.value, Meter.changes)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 3 6 2
# 2 5 7 4
# 3 8 7 6
# FINAL 8 4 4 7
# <<< END EXPECTED OUTPUT
