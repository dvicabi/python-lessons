# -*- coding: utf-8 -*-
# תרגיל 53 | פעולה על מטריצה א
# נושא: פונקציות עם רשימות | מקבץ: מתקדם
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו row_score(row,limit) המחזירה סכום ערכים לפחות limit. כתבו matrix_scores(matrix,limit) שקוראת לה לכל שורה ומחזירה רשימה של ניקוד השורות. בדקו את [[3, 5, 2], [5, 2, 3], [2, 3, 5]] עם סף 3 ו-5, והציגו מקור.
#
# הגבלות: רשימות, לולאות ופונקציות; ללא מבני נתונים אחרים.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# [8, 8, 8]
# [5, 5, 5]
# [[3, 5, 2], [5, 2, 3], [2, 3, 5]]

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
# matrix = [[3, 5, 2], [5, 2, 3], [2, 3, 5]]
# print(matrix_scores(matrix, 3))
# print(matrix_scores(matrix, 5))
# print(matrix)
# <<< END EXAMPLE SOLUTION
