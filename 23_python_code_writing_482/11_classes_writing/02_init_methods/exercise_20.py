# -*- coding: utf-8 -*-
# תרגיל 20 | ניהול אוסף אובייקטים ב
# נושא: בנאים ומתודות | מקבץ: אתגר
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו מחלקה Task עם code,minutes ומתודה fits(free) שמחזירה האם דקות מספיקות. כתבו מחלקה Planner עם free ומתודה choose(tasks) שבוחרת משימה ראשונה מתאימה בעלת משך מינימלי, מפחיתה זמן ומחזירה code או -1. צרו משימות (11,12), (12,6), (13,5); זמן התחלתי 12; קראו ל-choose פעמיים (רשימת המשימות אינה משתנה ומותר לחזור על משימה) והדפיסו קוד וזמן.
#
# הגבלות: __init__, self, מתודות, שינוי מצב והרכבת אובייקטים.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# 13 7
# 13 2

# כתבו את הקוד שלכם כאן:



# ------------------------------------------------------------
# פתרון לדוגמה (הערות בלבד; נסו קודם בעצמכם).
# >>> EXAMPLE SOLUTION
# class Task:
#     def __init__(self, code, minutes):
#         self.code = code
#         self.minutes = minutes
#
#     def fits(self, free):
#         return self.minutes <= free
#
# class Planner:
#     def __init__(self, free):
#         self.free = free
#
#     def choose(self, tasks):
#         best = -1
#         for i in range(len(tasks)):
#             if tasks[i].fits(self.free):
#                 if best == -1 or tasks[i].minutes < tasks[best].minutes:
#                     best = i
#         if best == -1:
#             return -1
#         self.free -= tasks[best].minutes
#         return tasks[best].code
#
# tasks = [Task(11, 12), Task(12, 6), Task(13, 5)]
# planner = Planner(12)
# print(planner.choose(tasks), planner.free)
# print(planner.choose(tasks), planner.free)
# <<< END EXAMPLE SOLUTION
