# -*- coding: utf-8 -*-
# תרגיל 12 | בנאי ותצוגה ב
# נושא: בנאים ומתודות | מקבץ: בסיסי
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו מחלקה Meter עם __init__(self,name,value) השומרת את שני הערכים. מתודה report מחזירה רשימה [name,value]. צרו M1 עם 6 ו-M2 עם 12; הדפיסו את report של כל אחד.
#
# הגבלות: __init__, self, מתודות, שינוי מצב והרכבת אובייקטים.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# ['M1', 6]
# ['M2', 12]

# כתבו את הקוד שלכם כאן:



# ------------------------------------------------------------
# פתרון לדוגמה (הערות בלבד; נסו קודם בעצמכם).
# >>> EXAMPLE SOLUTION
# class Meter:
#     def __init__(self, name, value):
#         self.name = name
#         self.value = value
#
#     def report(self):
#         return [self.name, self.value]
#
# first = Meter("M1", 6)
# second = Meter("M2", 12)
# print(first.report())
# print(second.report())
# <<< END EXAMPLE SOLUTION
