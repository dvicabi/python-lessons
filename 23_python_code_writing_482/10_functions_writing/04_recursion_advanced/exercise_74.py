# -*- coding: utf-8 -*-
# תרגיל 74 | רקורסיה: סכום מותנה ברשימה ב
# נושא: רקורסיה | מקבץ: מתקדם
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו sum_from(numbers,index,limit) המחזירה סכום ערכים לפחות limit החל מאינדקס index ועד הסוף באמצעות רקורסיה, בלי חיתוך או לולאה. עצירה כאשר index==len(numbers). בדקו על [4, 7, 3, 6, 6] מתחילת הרשימה ומאינדקס 2, ועל רשימה ריקה.
#
# הגבלות: רקורסיה עם תנאי עצירה; ללא לולאות בפתרון הפעולה.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# 23
# 12
# 0

# כתבו את הקוד שלכם כאן:



# ------------------------------------------------------------
# פתרון לדוגמה (הערות בלבד; נסו קודם בעצמכם).
# >>> EXAMPLE SOLUTION
# def sum_from(numbers, index, limit):
#     if index == len(numbers):
#         return 0
#     total = 0
#     if numbers[index] >= limit:
#         total = numbers[index]
#     return total + sum_from(numbers, index + 1, limit)
#
# numbers = [4, 7, 3, 6, 6]
# print(sum_from(numbers, 0, 4))
# print(sum_from(numbers, 2, 4))
# print(sum_from([], 0, 4))
# <<< END EXAMPLE SOLUTION
