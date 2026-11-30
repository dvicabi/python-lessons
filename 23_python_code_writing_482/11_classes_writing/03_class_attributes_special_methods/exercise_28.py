# -*- coding: utf-8 -*-
# תרגיל 28 | מתודות __str__ ו-__len__ ב
# נושא: מאפייני מחלקה ומתודות מיוחדות | מקבץ: מתקדם
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו מחלקה QueueBox עם רשימת items עצמאית בבנאי. מתודה add מוסיפה ערך. __len__ מחזירה מספר פריטים, __str__ מחזירה "Queue: " ואחריו מספר הפריטים כמחרוזת. צרו אובייקט, הוסיפו 6,12, הדפיסו אותו ואת len, הוסיפו 5 והדפיסו שוב.
#
# הגבלות: מאפייני מחלקה, classmethod, property ומתודות מיוחדות. רק לאחר שנלמדו.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# Queue: 2 2
# Queue: 3 3

# כתבו את הקוד שלכם כאן:



# ------------------------------------------------------------
# פתרון לדוגמה (הערות בלבד; נסו קודם בעצמכם).
# >>> EXAMPLE SOLUTION
# class QueueBox:
#     def __init__(self):
#         self.items = []
#
#     def add(self, value):
#         self.items.append(value)
#
#     def __len__(self):
#         return len(self.items)
#
#     def __str__(self):
#         return "Queue: " + str(len(self.items))
#
# queue = QueueBox()
# queue.add(6)
# queue.add(12)
# print(queue, len(queue))
# queue.add(5)
# print(queue, len(queue))
# <<< END EXAMPLE SOLUTION
