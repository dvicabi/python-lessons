# -*- coding: utf-8 -*-
# תרגיל 58 | העתקה עמוקה ועדכון ב
# נושא: פונקציות עם רשימות | מקבץ: אתגר
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו copy_matrix(matrix) היוצרת עותק עצמאי של כל שורה. כתבו update_diagonal(matrix,bonus) שקוראת לה ומגדילה אלכסון ראשי של מטריצה ריבועית ב-bonus, ומחזירה את העותק. בדקו על [[4, 7, 3], [7, 3, 4], [3, 4, 7]] עם 3; הדפיסו מקור ותוצאה.
#
# הגבלות: רשימות, לולאות ופונקציות; ללא מבני נתונים אחרים.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# [[7, 7, 3], [7, 6, 4], [3, 4, 10]]
# [[4, 7, 3], [7, 3, 4], [3, 4, 7]]

# כתבו את הקוד שלכם כאן:



# ------------------------------------------------------------
# פתרון לדוגמה (הערות בלבד; נסו קודם בעצמכם).
# >>> EXAMPLE SOLUTION
# def copy_matrix(matrix):
#     result = []
#     for row in matrix:
#         line = []
#         for value in row:
#             line.append(value)
#         result.append(line)
#     return result
#
# def update_diagonal(matrix, bonus):
#     result = copy_matrix(matrix)
#     for i in range(len(result)):
#         result[i][i] += bonus
#     return result
#
# matrix = [[4, 7, 3], [7, 3, 4], [3, 4, 7]]
# print(update_diagonal(matrix, 3))
# print(matrix)
# <<< END EXAMPLE SOLUTION
