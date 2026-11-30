# -*- coding: utf-8 -*-
# תרגיל 23 | classmethod להגדרת תעריף א
# נושא: מאפייני מחלקה ומתודות מיוחדות | מקבץ: בסיסי
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו מחלקה Service עם rate=3 כמאפיין מחלקה. הבנאי מקבל units; המתודה cost מחזירה units כפול rate. המתודה set_rate היא classmethod המחליפה rate ל-new_rate. צרו שני שירותים עם 4,9; הדפיסו עלויות לפני ואחרי שינוי rate ל-5.
#
# הגבלות: מאפייני מחלקה, classmethod, property ומתודות מיוחדות. רק לאחר שנלמדו.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# 12 27
# 20 45

# כתבו את הקוד שלכם כאן:



# ------------------------------------------------------------
# פתרון לדוגמה (הערות בלבד; נסו קודם בעצמכם).
# >>> EXAMPLE SOLUTION
# class Service:
#     rate = 3
#
#     def __init__(self, units):
#         self.units = units
#
#     def cost(self):
#         return self.units * self.rate
#
#     @classmethod
#     def set_rate(cls, new_rate):
#         cls.rate = new_rate
#
# first = Service(4)
# second = Service(9)
# print(first.cost(), second.cost())
# Service.set_rate(5)
# print(first.cost(), second.cost())
# <<< END EXAMPLE SOLUTION
