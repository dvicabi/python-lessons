# -*- coding: utf-8 -*-
# תרגיל 43 | פעולת סינון ג
# נושא: פונקציות עם רשימות | מקבץ: בסיסי
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו filter_values(numbers,limit) שמחזירה רשימה חדשה של ערכים לפחות limit, בסדר המקורי, בלי לשנות numbers. בדקו עם [5, 9, 4, 8, 7] וסף 5, עם סף 10 ועם רשימה ריקה. הדפיסו גם את המקור.
#
# הגבלות: רשימות, לולאות ופונקציות; ללא מבני נתונים אחרים.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# [5, 9, 8, 7]
# []
# []
# [5, 9, 4, 8, 7]

# כתבו את הקוד שלכם כאן:



# ------------------------------------------------------------
# פתרון לדוגמה (הערות בלבד; נסו קודם בעצמכם).
# >>> EXAMPLE SOLUTION
# def filter_values(numbers, limit):
#     result = []
#     for value in numbers:
#         if value >= limit:
#             result.append(value)
#     return result
#
# numbers = [5, 9, 4, 8, 7]
# print(filter_values(numbers, 5))
# print(filter_values(numbers, 10))
# print(filter_values([], 5))
# print(numbers)
# <<< END EXAMPLE SOLUTION
