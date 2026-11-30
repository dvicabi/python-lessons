# -*- coding: utf-8 -*-
# תרגיל 25 | property לחישוב ערך נגזר א
# נושא: מאפייני מחלקה ומתודות מיוחדות | מקבץ: בינוני
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו מחלקה Rectangle עם width,height. הגדירו property בשם area המחושב בכל גישה כמכפלת הצלעות. צרו מלבן 4 על 9, הדפיסו area, שנו width ל-7 והדפיסו שוב. אין לשמור area כמשתנה נפרד.
#
# הגבלות: מאפייני מחלקה, classmethod, property ומתודות מיוחדות. רק לאחר שנלמדו.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# 36
# 63

# כתבו את הקוד שלכם כאן:



# ------------------------------------------------------------
# פתרון לדוגמה (הערות בלבד; נסו קודם בעצמכם).
# >>> EXAMPLE SOLUTION
# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
#
#     @property
#     def area(self):
#         return self.width * self.height
#
# rect = Rectangle(4, 9)
# print(rect.area)
# rect.width = 7
# print(rect.area)
# <<< END EXAMPLE SOLUTION
