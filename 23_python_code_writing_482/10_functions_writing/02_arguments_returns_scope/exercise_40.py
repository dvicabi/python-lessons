# -*- coding: utf-8 -*-
# תרגיל 40 | סגירה פנימית ו-nonlocal ד
# נושא: פרמטרים, ברירות מחדל ותחום משתנים | מקבץ: אתגר
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. כתבו make_counter(start) המגדירה משתנה מקומי current ומחזירה פעולה פנימית add(amount). הפעולה הפנימית מעדכנת את current באמצעות nonlocal ומחזירה אותו. צרו שני מונים נפרדים שמתחילים ב-6,11. הוסיפו 5 לראשון, 6 לשני, ואז 11 לראשון; הדפיסו שלוש תוצאות.
#
# הגבלות: השתמשו ב-def, פרמטרים ובמושגי scope המפורשים בשאלה. ללא מחלקות ומילונים.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# ללא קלט.
# פלט נדרש:
# 11
# 17
# 22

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
# first = make_counter(6)
# second = make_counter(11)
# print(first(5))
# print(second(6))
# print(first(11))
# <<< END EXAMPLE SOLUTION
