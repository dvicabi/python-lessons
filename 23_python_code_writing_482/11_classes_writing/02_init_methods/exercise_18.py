# -*- coding: utf-8 -*-
# תרגיל 18 | הרכבה בין אובייקטים ב
# נושא: בנאים ומתודות | מקבץ: מתקדם
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו מחלקה Product עם price ו-stock ומתודה take(qty) שמפחיתה רק כמות חיובית זמינה ומחזירה דגל. כתבו מחלקה Register עם revenue=0 ומתודה sell(product,qty) שקוראת ל-take ומגדילה הכנסה רק בהצלחה. מוצר במחיר 5 ומלאי 12. נסו למכור 6 ואז 12 ואז 6. הדפיסו תוצאה, מלאי והכנסה בכל ניסיון.
#
# הגבלות: __init__, self, מתודות, שינוי מצב והרכבת אובייקטים.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# True 6 30
# False 6 30
# True 0 60

# כתבו את הקוד שלכם כאן:



# ------------------------------------------------------------
# פתרון לדוגמה (הערות בלבד; נסו קודם בעצמכם).
# >>> EXAMPLE SOLUTION
# class Product:
#     def __init__(self, price, stock):
#         self.price = price
#         self.stock = stock
#
#     def take(self, qty):
#         if qty > 0 and qty <= self.stock:
#             self.stock -= qty
#             return True
#         return False
#
# class Register:
#     def __init__(self):
#         self.revenue = 0
#
#     def sell(self, product, qty):
#         if product.take(qty):
#             self.revenue += product.price * qty
#             return True
#         return False
#
# product = Product(5, 12)
# register = Register()
# for qty in [6, 12, 6]:
#     print(register.sell(product, qty), product.stock, register.revenue)
# <<< END EXAMPLE SOLUTION
