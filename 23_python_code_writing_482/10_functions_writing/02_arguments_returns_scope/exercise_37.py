# -*- coding: utf-8 -*-
# תרגיל 37 | סגירה פנימית ו-nonlocal א
# נושא: פרמטרים, ברירות מחדל ותחום משתנים | מקבץ: אתגר
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו make_counter(start) המגדירה משתנה מקומי current ומחזירה פעולה פנימית add(amount). הפעולה הפנימית מעדכנת את current באמצעות nonlocal ומחזירה אותו. צרו שני מונים נפרדים שמתחילים ב-3,5. הוסיפו 2 לראשון, 3 לשני, ואז 5 לראשון; הדפיסו שלוש תוצאות.
#
# הגבלות: השתמשו ב-def, פרמטרים ובמושגי scope המפורשים בשאלה. ללא מחלקות ומילונים.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# 5
# 8
# 10

# כתבו את הקוד שלכם כאן:



# ------------------------------------------------------------
# פתרון לדוגמה (הערות בלבד; נסו קודם בעצמכם).
# >>> EXAMPLE SOLUTION
# def make_counter(start):
#     current = start
#     def add(amount):
#         nonlocal current
#         current += amount
#         return current
#     return add
#
# first = make_counter(3)
# second = make_counter(5)
# print(first(2))
# print(second(3))
# print(first(5))
# <<< END EXAMPLE SOLUTION
