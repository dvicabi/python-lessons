# -*- coding: utf-8 -*-
# תרגיל 35 | פולימורפיזם ברשימת אובייקטים א
# נושא: ירושה ופולימורפיזם | מקבץ: בינוני
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו מחלקה Task עם units ומתודה cost המחזירה units. מחלקה HeavyTask דורסת cost ומכפילה ב-3. צרו רשימה עם Task(4), HeavyTask(9), Task(3). עברו על הרשימה, הדפיסו cost מכל אובייקט וסכום. אל תבדקו את סוג האובייקט.
#
# הגבלות: ירושה, super, דריסת מתודות ופולימורפיזם. ללא מילונים, סטים או טאפל.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# 4
# 27
# 3
# Total: 34

# כתבו את הקוד שלכם כאן:



# ------------------------------------------------------------
# פתרון לדוגמה (הערות בלבד; נסו קודם בעצמכם).
# >>> EXAMPLE SOLUTION
# class Task:
#     def __init__(self, units):
#         self.units = units
#
#     def cost(self):
#         return self.units
#
# class HeavyTask(Task):
#     def cost(self):
#         return self.units * 3
#
# tasks = [Task(4), HeavyTask(9), Task(3)]
# total = 0
# for task in tasks:
#     value = task.cost()
#     total += value
#     print(value)
# print("Total:", total)
# <<< END EXAMPLE SOLUTION
