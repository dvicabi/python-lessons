# -*- coding: utf-8 -*-
# תרגיל 49 | ספירת מופעים באמצעות פעולות א
# נושא: פונקציות עם רשימות | מקבץ: בינוני
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו count_value(numbers,target) שמחזירה מספר מופעים ללא count. כתבו summarize(numbers) שמחזירה רשימה של [ערך,כמות מופעים] עבור ערכים ייחודיים בסדר הופעה. חובה לקרוא ל-count_value. בדקו על [3, 5, 3, 2, 5] ורשימה ריקה.
#
# הגבלות: רשימות, לולאות ופונקציות; ללא מבני נתונים אחרים.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# [[3, 2], [5, 2], [2, 1]]
# []

# כתבו את הקוד שלכם כאן:



# ------------------------------------------------------------
# פתרון לדוגמה (הערות בלבד; נסו קודם בעצמכם).
# >>> EXAMPLE SOLUTION
# def count_value(numbers, target):
#     count = 0
#     for value in numbers:
#         if value == target:
#             count += 1
#     return count
#
# def summarize(numbers):
#     seen = []
#     result = []
#     for value in numbers:
#         if value not in seen:
#             seen.append(value)
#             result.append([value, count_value(numbers, value)])
#     return result
#
# print(summarize([3, 5, 3, 2, 5]))
# print(summarize([]))
# <<< END EXAMPLE SOLUTION
