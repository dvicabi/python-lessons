# -*- coding: utf-8 -*-
# תרגיל 42 | פעולת סינון ב
# נושא: פונקציות עם רשימות | מקבץ: בסיסי
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו filter_values(numbers,limit) שמחזירה רשימה חדשה של ערכים לפחות limit, בסדר המקורי, בלי לשנות numbers. בדקו עם [4, 7, 3, 6, 6] וסף 4, עם סף 8 ועם רשימה ריקה. הדפיסו גם את המקור.
#
# הגבלות: רשימות, לולאות ופונקציות; ללא מבני נתונים אחרים.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# [4, 7, 6, 6]
# []
# []
# [4, 7, 3, 6, 6]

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
# numbers = [4, 7, 3, 6, 6]
# print(filter_values(numbers, 4))
# print(filter_values(numbers, 8))
# print(filter_values([], 4))
# print(numbers)
# <<< END EXAMPLE SOLUTION
