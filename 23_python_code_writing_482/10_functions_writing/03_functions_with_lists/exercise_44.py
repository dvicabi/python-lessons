# -*- coding: utf-8 -*-
# תרגיל 44 | פעולת סינון ד
# נושא: פונקציות עם רשימות | מקבץ: בסיסי
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו filter_values(numbers,limit) שמחזירה רשימה חדשה של ערכים לפחות limit, בסדר המקורי, בלי לשנות numbers. בדקו עם [6, 11, 5, 10, 8] וסף 6, עם סף 12 ועם רשימה ריקה. הדפיסו גם את המקור.
#
# הגבלות: רשימות, לולאות ופונקציות; ללא מבני נתונים אחרים.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# [6, 11, 10, 8]
# []
# []
# [6, 11, 5, 10, 8]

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
# numbers = [6, 11, 5, 10, 8]
# print(filter_values(numbers, 6))
# print(filter_values(numbers, 12))
# print(filter_values([], 6))
# print(numbers)
# <<< END EXAMPLE SOLUTION
