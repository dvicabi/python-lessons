# -*- coding: utf-8 -*-
# תרגיל 16 | מונה מוגבל ב
# נושא: בנאים ומתודות | מקבץ: מתקדם
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו מחלקה Counter עם בנאי limit וערך value=0. מתודה add(amount) מאפשרת שינוי רק אם הערך המוצע בטווח 0 עד limit כולל. מתודה reset מאפסת. צרו מונה limit=12, בצעו add(6), add(12), add(-5), הציגו אחרי כל ניסיון סטטוס וערך, ואז אפסו והציגו.
#
# הגבלות: __init__, self, מתודות, שינוי מצב והרכבת אובייקטים.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# True 6
# False 6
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
# counter = Counter(12)
# for amount in [6, 12, -5]:
#     print(counter.add(amount), counter.value)
# counter.reset()
# print(counter.value)
# <<< END EXAMPLE SOLUTION
