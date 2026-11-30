# -*- coding: utf-8 -*-
# תרגיל 54 | פעולה על מטריצה ב
# נושא: פונקציות עם רשימות | מקבץ: מתקדם
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו row_score(row,limit) המחזירה סכום ערכים לפחות limit. כתבו matrix_scores(matrix,limit) שקוראת לה לכל שורה ומחזירה רשימה של ניקוד השורות. בדקו את [[4, 7, 3], [7, 3, 4], [3, 4, 7]] עם סף 4 ו-7, והציגו מקור.
#
# הגבלות: רשימות, לולאות ופונקציות; ללא מבני נתונים אחרים.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# [11, 11, 11]
# [7, 7, 7]
# [[4, 7, 3], [7, 3, 4], [3, 4, 7]]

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
# matrix = [[4, 7, 3], [7, 3, 4], [3, 4, 7]]
# print(matrix_scores(matrix, 4))
# print(matrix_scores(matrix, 7))
# print(matrix)
# <<< END EXAMPLE SOLUTION
