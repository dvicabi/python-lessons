# -*- coding: utf-8 -*-
# תרגיל 41 | פעולת סינון א
# נושא: פונקציות עם רשימות | מקבץ: בסיסי
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו filter_values(numbers,limit) שמחזירה רשימה חדשה של ערכים לפחות limit, בסדר המקורי, בלי לשנות numbers. בדקו עם [3, 5, 2, 4, 5] וסף 3, עם סף 6 ועם רשימה ריקה. הדפיסו גם את המקור.
#
# הגבלות: רשימות, לולאות ופונקציות; ללא מבני נתונים אחרים.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# [3, 5, 4, 5]
# []
# []
# [3, 5, 2, 4, 5]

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
# numbers = [3, 5, 2, 4, 5]
# print(filter_values(numbers, 3))
# print(filter_values(numbers, 6))
# print(filter_values([], 3))
# print(numbers)
# <<< END EXAMPLE SOLUTION
