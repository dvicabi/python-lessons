# -*- coding: utf-8 -*-
# תרגיל 34 | בנאי של מחלקת בסיס באמצעות super ב
# נושא: ירושה ופולימורפיזם | מקבץ: בינוני
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו מחלקה Product עם name,price ומתודה total(qty). מחלקה DiscountProduct יורשת, מקבלת גם discount קבוע ליחידה, קוראת ל-super בבנאי ודורסת total כך שתשתמש במחיר פחות discount (מובטח חיובי). צרו מוצר רגיל במחיר 12, מוזל במחיר 12 ובהנחה 5; הדפיסו מחיר 6 יחידות מכל סוג.
#
# הגבלות: ירושה, super, דריסת מתודות ופולימורפיזם. ללא מילונים, סטים או טאפל.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# 72 42

# כתבו את הקוד שלכם כאן:



# ------------------------------------------------------------
# פתרון לדוגמה (הערות בלבד; נסו קודם בעצמכם).
# >>> EXAMPLE SOLUTION
# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#
#     def total(self, qty):
#         return self.price * qty
#
# class DiscountProduct(Product):
#     def __init__(self, name, price, discount):
#         super().__init__(name, price)
#         self.discount = discount
#
#     def total(self, qty):
#         return (self.price - self.discount) * qty
#
# a = Product("A", 12)
# b = DiscountProduct("B", 12, 5)
# print(a.total(6), b.total(6))
# <<< END EXAMPLE SOLUTION
