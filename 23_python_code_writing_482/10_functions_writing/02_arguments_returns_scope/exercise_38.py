# -*- coding: utf-8 -*-
# תרגיל 38 | סגירה פנימית ו-nonlocal ב
# נושא: פרמטרים, ברירות מחדל ותחום משתנים | מקבץ: אתגר
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו make_counter(start) המגדירה משתנה מקומי current ומחזירה פעולה פנימית add(amount). הפעולה הפנימית מעדכנת את current באמצעות nonlocal ומחזירה אותו. צרו שני מונים נפרדים שמתחילים ב-4,7. הוסיפו 3 לראשון, 4 לשני, ואז 7 לראשון; הדפיסו שלוש תוצאות.
#
# הגבלות: השתמשו ב-def, פרמטרים ובמושגי scope המפורשים בשאלה. ללא מחלקות ומילונים.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# 7
# 11
# 14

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
# first = make_counter(4)
# second = make_counter(7)
# print(first(3))
# print(second(4))
# print(first(7))
# <<< END EXAMPLE SOLUTION
