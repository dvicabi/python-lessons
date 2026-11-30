# -*- coding: utf-8 -*-
# תרגיל 38 | הרחבת מתודה עם super ב
# נושא: ירושה ופולימורפיזם | מקבץ: מתקדם
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו מחלקה Report עם points ומתודה score המחזירה points כפול 2. מחלקה BonusReport יורשת, מוסיפה bonus בבנאי בעזרת super, ודורסת score כך שתוסיף bonus לתוצאת super().score(). צרו Report(6) ו-BonusReport(12,5), הדפיסו ניקוד, שנו points של השני ל-6, והדפיסו שוב.
#
# הגבלות: ירושה, super, דריסת מתודות ופולימורפיזם. ללא מילונים, סטים או טאפל.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# 12 29
# 12 17

# כתבו את הקוד שלכם כאן:



# ------------------------------------------------------------
# פתרון לדוגמה (הערות בלבד; נסו קודם בעצמכם).
# >>> EXAMPLE SOLUTION
# class Report:
#     def __init__(self, points):
#         self.points = points
#
#     def score(self):
#         return self.points * 2
#
# class BonusReport(Report):
#     def __init__(self, points, bonus):
#         super().__init__(points)
#         self.bonus = bonus
#
#     def score(self):
#         return super().score() + self.bonus
#
# first = Report(6)
# second = BonusReport(12, 5)
# print(first.score(), second.score())
# second.points = 6
# print(first.score(), second.score())
# <<< END EXAMPLE SOLUTION
