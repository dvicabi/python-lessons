# תרחישי קבלה

בכל תרחיש מתחילים מחדש מ-starter/scenario.py ומשנים רק את השורות המפורטות. התוצאות החיצוניות קבועות; דרך המימוש שלכם חופשית.

## תרחיש 1: שיבוץ רגיל

כל ארבעת הלומדים מקבלים חונך.

נתוני ההתחלה ללא שינוי.

**תוצאה נדרשת:**

```text
result = "OK"
matches = [[2, 2, 1], [0, 0, 0], [1, 1, 0], [3, 0, 1]]
waiting = []
pending_after = [False, False, False, False]
slots_after = [[False, False], [False, False], [False, False]]
quota_after = [0, 0, 0]
```

---

## תרחיש 2: מכסה חסרה

לומד 3 לא יכול לקבל מפגש נוסף.

```python
quota = [1, 1, 1]
```

**תוצאה נדרשת:**

```text
result = "OK"
matches = [[2, 2, 1], [0, 0, 0], [1, 1, 0]]
waiting = [3]
pending_after = [False, False, False, True]
slots_after = [[False, True], [False, False], [False, False]]
quota_after = [0, 0, 0]
```

---

## תרחיש 3: העדפת זמן

זמן 1 מועדף ללומד 0.

```python
learner_slots = [[1, 0], [0], [1, 0], [0, 1]]
```

**תוצאה נדרשת:**

```text
result = "OK"
matches = [[2, 2, 1], [0, 0, 1], [1, 0, 0], [3, 1, 0]]
waiting = []
pending_after = [False, False, False, False]
slots_after = [[False, False], [False, False], [False, False]]
quota_after = [0, 0, 0]
```

---

## תרחיש 4: אין חונך במקצוע

לומד 2 ממתין.

```python
subject = [1, 1, 3, 1]
```

**תוצאה נדרשת:**

```text
result = "OK"
matches = [[0, 0, 0], [1, 1, 0], [3, 0, 1]]
waiting = [2]
pending_after = [False, False, True, False]
slots_after = [[False, False], [False, False], [False, True]]
quota_after = [0, 0, 1]
```

---

## תרחיש 5: ללא ממתינים

אין שינוי.

```python
pending = [False, False, False, False]
```

**תוצאה נדרשת:**

```text
result = "OK"
matches = []
waiting = []
pending_after = [False, False, False, False]
slots_after = [[True, True], [True, False], [False, True]]
quota_after = [2, 1, 1]
```


## סבב שני

ממתין חדש לאחר שכל המכסות נוצלו. אין להקצות זמן מחדש ללא אספקת מכסה.

הריצו קודם את התרחיש הראשון. לאחריו העבירו מצב:

```python
mentor_slots = slots_after
quota = quota_after
pending = [True, False, False, False]
```

הריצו שוב את הרכיבים ללא נתוני התחלה חדשים.

```text
result = "OK"
matches = []
waiting = [0]
pending_after = [True, False, False, False]
slots_after = [[False, False], [False, False], [False, False]]
quota_after = [0, 0, 0]
```

## בדיקות שהצוות ממציא

הוסיפו מקרה גבול, כשל ברכיב יחיד ומקרה שבו שתי חלופות מובילות לתוצאה שונה. לפני הרצה כתבו תחזית והכינו טבלת מעקב עצמאית.
