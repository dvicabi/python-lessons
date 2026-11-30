# -*- coding: utf-8 -*-
# תרגיל 36 | פולימורפיזם ברשימת אובייקטים ב
# נושא: ירושה ופולימורפיזם | מקבץ: מתקדם
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו מחלקה Task עם units ומתודה cost המחזירה units. מחלקה HeavyTask דורסת cost ומכפילה ב-5. צרו רשימה עם Task(6), HeavyTask(12), Task(5). עברו על הרשימה, הדפיסו cost מכל אובייקט וסכום. אל תבדקו את סוג האובייקט.
#
# הגבלות: ירושה, super, דריסת מתודות ופולימורפיזם. ללא מילונים, סטים או טאפל.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# 6
# 60
# 5
# Total: 71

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
#         return self.units * 5
#
# tasks = [Task(6), HeavyTask(12), Task(5)]
# total = 0
# for task in tasks:
#     value = task.cost()
#     total += value
#     print(value)
# print("Total:", total)
# <<< END EXAMPLE SOLUTION
