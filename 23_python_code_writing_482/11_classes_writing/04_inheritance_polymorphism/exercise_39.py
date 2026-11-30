# -*- coding: utf-8 -*-
# תרגיל 39 | מערכת רכיבים עם ירושה א
# נושא: ירושה ופולימורפיזם | מקבץ: אתגר
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו מחלקה Account עם balance ומתודה charge(amount) המחזירה True ומפחיתה רק סכום חיובי שיש לו כיסוי. מחלקה FeeAccount דורשת עמלה קבועה 3 לכל חיוב חיובי, וקוראת למתודת הבסיס עם amount+עמלה. כתבו Manager שמקבל רשימת חשבונות ומתודה process(index,amount) הבודקת אינדקס חוקי וקוראת ל-charge. צרו רגיל עם 9 וחשבון עמלה עם 9, בצעו חיובים [0,4], [1,4], [1,9], [2,1], [1,0]. הדפיסו תוצאה ויתרות אחרי כל בקשה.
#
# הגבלות: ירושה, super, דריסת מתודות ופולימורפיזם. ללא מילונים, סטים או טאפל.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# True 5 9
# True 5 2
# False 5 2
# False 5 2
# False 5 2

# כתבו את הקוד שלכם כאן:



# ------------------------------------------------------------
# פתרון לדוגמה (הערות בלבד; נסו קודם בעצמכם).
# >>> EXAMPLE SOLUTION
# class Account:
#     def __init__(self, balance):
#         self.balance = balance
#
#     def charge(self, amount):
#         if amount > 0 and amount <= self.balance:
#             self.balance -= amount
#             return True
#         return False
#
# class FeeAccount(Account):
#     def charge(self, amount):
#         if amount <= 0:
#             return False
#         return super().charge(amount + 3)
#
# class Manager:
#     def __init__(self, accounts):
#         self.accounts = accounts
#
#     def process(self, index, amount):
#         if index < 0 or index >= len(self.accounts):
#             return False
#         return self.accounts[index].charge(amount)
#
# a = Account(9)
# b = FeeAccount(9)
# manager = Manager([a, b])
# for row in [[0, 4], [1, 4], [1, 9], [2, 1], [1, 0]]:
#     print(manager.process(row[0], row[1]), a.balance, b.balance)
# <<< END EXAMPLE SOLUTION
