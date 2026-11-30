# -*- coding: utf-8 -*-
# תרגיל 22 | מאפיין מחלקה לספירת מופעים ב
# נושא: מאפייני מחלקה ומתודות מיוחדות | מקבץ: בסיסי
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו מחלקה Ticket עם מאפיין מחלקה total=0. כל יצירת כרטיס מגדילה total פעם אחת ושומרת code אישי. צרו כרטיסים 6,12, הדפיסו total והקודים; צרו 5 והדפיסו שוב total והקוד.
#
# הגבלות: מאפייני מחלקה, classmethod, property ומתודות מיוחדות. רק לאחר שנלמדו.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# 2 6 12
# 3 5

# כתבו את הקוד שלכם כאן:



# ------------------------------------------------------------
# פתרון לדוגמה (הערות בלבד; נסו קודם בעצמכם).
# >>> EXAMPLE SOLUTION
# class Ticket:
#     total = 0
#
#     def __init__(self, code):
#         self.code = code
#         Ticket.total += 1
#
# first = Ticket(6)
# second = Ticket(12)
# print(Ticket.total, first.code, second.code)
# third = Ticket(5)
# print(Ticket.total, third.code)
# <<< END EXAMPLE SOLUTION
