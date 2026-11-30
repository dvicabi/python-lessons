# -*- coding: utf-8 -*-
# תרגיל 21 | מאפיין מחלקה לספירת מופעים א
# נושא: מאפייני מחלקה ומתודות מיוחדות | מקבץ: בסיסי
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו מחלקה Ticket עם מאפיין מחלקה total=0. כל יצירת כרטיס מגדילה total פעם אחת ושומרת code אישי. צרו כרטיסים 4,9, הדפיסו total והקודים; צרו 3 והדפיסו שוב total והקוד.
#
# הגבלות: מאפייני מחלקה, classmethod, property ומתודות מיוחדות. רק לאחר שנלמדו.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# 2 4 9
# 3 3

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
# first = Ticket(4)
# second = Ticket(9)
# print(Ticket.total, first.code, second.code)
# third = Ticket(3)
# print(Ticket.total, third.code)
# <<< END EXAMPLE SOLUTION
