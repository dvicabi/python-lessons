# -*- coding: utf-8 -*-
# תרגיל 15 | מונה מוגבל א
# נושא: בנאים ומתודות | מקבץ: בינוני
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו מחלקה Counter עם בנאי limit וערך value=0. מתודה add(amount) מאפשרת שינוי רק אם הערך המוצע בטווח 0 עד limit כולל. מתודה reset מאפסת. צרו מונה limit=9, בצעו add(4), add(9), add(-3), הציגו אחרי כל ניסיון סטטוס וערך, ואז אפסו והציגו.
#
# הגבלות: __init__, self, מתודות, שינוי מצב והרכבת אובייקטים.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# True 4
# False 4
# True 1
# 0

# כתבו את הקוד שלכם כאן:



# ------------------------------------------------------------
# פתרון לדוגמה (הערות בלבד; נסו קודם בעצמכם).
# >>> EXAMPLE SOLUTION
# class Counter:
#     def __init__(self, limit):
#         self.limit = limit
#         self.value = 0
#
#     def add(self, amount):
#         proposed = self.value + amount
#         if proposed >= 0 and proposed <= self.limit:
#             self.value = proposed
#             return True
#         return False
#
#     def reset(self):
#         self.value = 0
#
# counter = Counter(9)
# for amount in [4, 9, -3]:
#     print(counter.add(amount), counter.value)
# counter.reset()
# print(counter.value)
# <<< END EXAMPLE SOLUTION
