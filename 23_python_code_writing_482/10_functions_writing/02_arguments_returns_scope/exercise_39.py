# -*- coding: utf-8 -*-
# תרגיל 39 | סגירה פנימית ו-nonlocal ג
# נושא: פרמטרים, ברירות מחדל ותחום משתנים | מקבץ: אתגר
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו make_counter(start) המגדירה משתנה מקומי current ומחזירה פעולה פנימית add(amount). הפעולה הפנימית מעדכנת את current באמצעות nonlocal ומחזירה אותו. צרו שני מונים נפרדים שמתחילים ב-5,9. הוסיפו 4 לראשון, 5 לשני, ואז 9 לראשון; הדפיסו שלוש תוצאות.
#
# הגבלות: השתמשו ב-def, פרמטרים ובמושגי scope המפורשים בשאלה. ללא מחלקות ומילונים.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# 9
# 14
# 18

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
# first = make_counter(5)
# second = make_counter(9)
# print(first(4))
# print(second(5))
# print(first(9))
# <<< END EXAMPLE SOLUTION
