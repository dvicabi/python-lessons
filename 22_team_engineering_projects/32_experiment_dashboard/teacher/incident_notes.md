# הזרקת תקלה

בעותק נפרד של reference.py בלבד, החליפו פעם אחת:

```python
if impressions_plan[i] >= minimum and conversions_plan[i] > 0 and audit_ok:
```

ב:

```python
if impressions_plan[i] > minimum and conversions_plan[i] > 0 and audit_ok:
```

הסף הוא לפחות, לא יותר. בדקו 19,20,21.

אל תחשפו מראש את הקטע שהוחלף. אם התלמידים בחרו ארכיטקטורה אחרת, צרו אצלם תקלה מקבילה רק בהסכמתם ובעותק, או השתמשו בגרסת המורה לתרגיל. הבדיקה האוטומטית מאמתת שגרסת המקור מצליחה ושהשינוי המכוון מזוהה.
