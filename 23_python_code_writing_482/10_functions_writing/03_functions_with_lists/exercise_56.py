# -*- coding: utf-8 -*-
# תרגיל 56 | פעולה על מטריצה ד
# נושא: פונקציות עם רשימות | מקבץ: אתגר
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו row_score(row,limit) המחזירה סכום ערכים לפחות limit. כתבו matrix_scores(matrix,limit) שקוראת לה לכל שורה ומחזירה רשימה של ניקוד השורות. בדקו את [[6, 11, 5], [11, 5, 6], [5, 6, 11]] עם סף 6 ו-11, והציגו מקור.
#
# הגבלות: רשימות, לולאות ופונקציות; ללא מבני נתונים אחרים.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# [17, 17, 17]
# [11, 11, 11]
# [[6, 11, 5], [11, 5, 6], [5, 6, 11]]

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
# matrix = [[6, 11, 5], [11, 5, 6], [5, 6, 11]]
# print(matrix_scores(matrix, 6))
# print(matrix_scores(matrix, 11))
# print(matrix)
# <<< END EXAMPLE SOLUTION
