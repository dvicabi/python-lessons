# -*- coding: utf-8 -*-
# תרגיל 24 | classmethod להגדרת תעריף ב
# נושא: מאפייני מחלקה ומתודות מיוחדות | מקבץ: בינוני
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו מחלקה Service עם rate=5 כמאפיין מחלקה. הבנאי מקבל units; המתודה cost מחזירה units כפול rate. המתודה set_rate היא classmethod המחליפה rate ל-new_rate. צרו שני שירותים עם 6,12; הדפיסו עלויות לפני ואחרי שינוי rate ל-7.
#
# הגבלות: מאפייני מחלקה, classmethod, property ומתודות מיוחדות. רק לאחר שנלמדו.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# 30 60
# 42 84

# כתבו את הקוד שלכם כאן:



# ------------------------------------------------------------
# פתרון לדוגמה (הערות בלבד; נסו קודם בעצמכם).
# >>> EXAMPLE SOLUTION
# class Service:
#     rate = 5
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
# first = Service(6)
# second = Service(12)
# print(first.cost(), second.cost())
# Service.set_rate(7)
# print(first.cost(), second.cost())
# <<< END EXAMPLE SOLUTION
