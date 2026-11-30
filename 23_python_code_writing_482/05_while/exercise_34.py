# -*- coding: utf-8 -*-
# תרגיל 34 | תור טיפול: מעבדה
# נושא: לולאות while | מקבץ: אתגר
#
# כתבו תוכנית חדשה לפי הדרישות הבאות:
#
# 1. קלטו מספר סבבים n ותור התחלתי לא שלילי. בכל סבב קלטו מספר מצטרפים לא שלילי, הוסיפו לתור וטפלו בעד 2 ממתינים (או כולם אם פחות). הדפיסו מטופלים ותור אחרי כל סבב. בסוף סך מטופלים ומאזן.
#
# הגבלות: השתמשו ב-while ובתנאים, לא ב-for או במבני נתונים. סיום באמצעות תנאי הלולאה.
#
# דוגמאות להרצה (לא להדפיס את כותרות הקלט והפלט):
#
# דוגמה 1:
# קלט (כל ערך בשורה):
# 4
# 2
# 3
# 0
# 4
# 1
# פלט נדרש:
# 2 3
# 2 1
# 2 3
# 2 2
# Total: 8
# Check: True
#
# דוגמה 2:
# קלט (כל ערך בשורה):
# 1
# 0
# 0
# פלט נדרש:
# 0 0
# Total: 0
# Check: True

# כתבו את הקוד שלכם כאן:



# ------------------------------------------------------------
# פתרון לדוגמה (הערות בלבד; נסו קודם בעצמכם).
# >>> EXAMPLE SOLUTION
# n = int(input())
# waiting = int(input())
# initial = waiting
# arrived = 0
# served = 0
# i = 0
# while i < n:
#     incoming = int(input())
#     waiting += incoming
#     arrived += incoming
#     take = waiting
#     if take > 2:
#         take = 2
#     waiting -= take
#     served += take
#     print(take, waiting)
#     i += 1
# print("Total:", served)
# print("Check:", initial + arrived == served + waiting)
# <<< END EXAMPLE SOLUTION
