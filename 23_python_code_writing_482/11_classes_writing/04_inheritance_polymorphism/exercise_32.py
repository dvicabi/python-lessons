# -*- coding: utf-8 -*-
# תרגיל 32 | ירושה ודריסת מתודה ב
# נושא: ירושה ופולימורפיזם | מקבץ: בסיסי
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו מחלקה Device עם name ומתודה power שמחזירה 6. כתבו מחלקה AdvancedDevice שיורשת ממנה ודורסת power כדי להחזיר 12. צרו מכשיר רגיל A ומתקדם B. הדפיסו name ו-power של כל אחד.
#
# הגבלות: ירושה, super, דריסת מתודות ופולימורפיזם. ללא מילונים, סטים או טאפל.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# A 6
# B 12

# כתבו את הקוד שלכם כאן:



# ------------------------------------------------------------
# פתרון לדוגמה (הערות בלבד; נסו קודם בעצמכם).
# >>> EXAMPLE SOLUTION
# class Device:
#     def __init__(self, name):
#         self.name = name
#
#     def power(self):
#         return 6
#
# class AdvancedDevice(Device):
#     def power(self):
#         return 12
#
# a = Device("A")
# b = AdvancedDevice("B")
# print(a.name, a.power())
# print(b.name, b.power())
# <<< END EXAMPLE SOLUTION
