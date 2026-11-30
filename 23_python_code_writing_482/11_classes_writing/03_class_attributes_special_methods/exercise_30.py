# -*- coding: utf-8 -*-
# תרגיל 30 | מתודה מיוחדת להשוואה ב
# נושא: מאפייני מחלקה ומתודות מיוחדות | מקבץ: אתגר
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו מחלקה Score עם points. הגדירו __lt__(self,other) המחזירה True כאשר points של self קטן משל other. צרו שלושה אובייקטים 6,12,6. הדפיסו a<b, b<a, a<c והשוו גם שינוי points של c ל-11.
#
# הגבלות: מאפייני מחלקה, classmethod, property ומתודות מיוחדות. רק לאחר שנלמדו.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# True False False
# True

# כתבו את הקוד שלכם כאן:



# ------------------------------------------------------------
# פתרון לדוגמה (הערות בלבד; נסו קודם בעצמכם).
# >>> EXAMPLE SOLUTION
# class Score:
#     def __init__(self, points):
#         self.points = points
#
#     def __lt__(self, other):
#         return self.points < other.points
#
# a = Score(6)
# b = Score(12)
# c = Score(6)
# print(a < b, b < a, a < c)
# c.points = 11
# print(a < c)
# <<< END EXAMPLE SOLUTION
