# -*- coding: utf-8 -*-
# תרגיל 13 | מכסה ושינוי מצב א
# נושא: בנאים ומתודות | מקבץ: בסיסי
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו מחלקה Wallet עם בנאי שמקבל balance. מתודה spend(qty) מחזירה True ומפחיתה כמות רק אם qty חיובית ולא גדולה מהיתרה; אחרת False בלי שינוי. צרו ארנק עם 9, נסו לצרוך 3, 9, 6, 0, והדפיסו לכל ניסיון תוצאה ויתרה.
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
# True 0
# False 0

# כתבו את הקוד שלכם כאן:



# ------------------------------------------------------------
# פתרון לדוגמה (הערות בלבד; נסו קודם בעצמכם).
# >>> EXAMPLE SOLUTION
# class Wallet:
#     def __init__(self, balance):
#         self.balance = balance
#
#     def spend(self, qty):
#         if qty > 0 and qty <= self.balance:
#             self.balance -= qty
#             return True
#         return False
#
# wallet = Wallet(9)
# for qty in [3, 9, 6, 0]:
#     print(wallet.spend(qty), wallet.balance)
# <<< END EXAMPLE SOLUTION
