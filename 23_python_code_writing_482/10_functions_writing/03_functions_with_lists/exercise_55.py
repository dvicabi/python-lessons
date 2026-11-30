# -*- coding: utf-8 -*-
# תרגיל 55 | פעולה על מטריצה ג
# נושא: פונקציות עם רשימות | מקבץ: מתקדם
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו row_score(row,limit) המחזירה סכום ערכים לפחות limit. כתבו matrix_scores(matrix,limit) שקוראת לה לכל שורה ומחזירה רשימה של ניקוד השורות. בדקו את [[5, 9, 4], [9, 4, 5], [4, 5, 9]] עם סף 5 ו-9, והציגו מקור.
#
# הגבלות: רשימות, לולאות ופונקציות; ללא מבני נתונים אחרים.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# [14, 14, 14]
# [9, 9, 9]
# [[5, 9, 4], [9, 4, 5], [4, 5, 9]]

# כתבו את הקוד שלכם כאן:



# ------------------------------------------------------------
# פתרון לדוגמה (הערות בלבד; נסו קודם בעצמכם).
# >>> EXAMPLE SOLUTION
# def row_score(row, limit):
#     total = 0
#     for value in row:
#         if value >= limit:
#             total += value
#     return total
#
# def matrix_scores(matrix, limit):
#     result = []
#     for row in matrix:
#         result.append(row_score(row, limit))
#     return result
#
# matrix = [[5, 9, 4], [9, 4, 5], [4, 5, 9]]
# print(matrix_scores(matrix, 5))
# print(matrix_scores(matrix, 9))
# print(matrix)
# <<< END EXAMPLE SOLUTION
