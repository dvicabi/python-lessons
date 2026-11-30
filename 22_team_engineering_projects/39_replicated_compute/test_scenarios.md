# תרחישי קבלה

בכל תרחיש מתחילים מחדש מ-starter/scenario.py ומשנים רק את השורות המפורטות. התוצאות החיצוניות קבועות; דרך המימוש שלכם חופשית.

## תרחיש 1: סבב רגיל

העבודה השנייה צורכת זמן אך נשארת פתוחה בגלל אי התאמה.

נתוני ההתחלה ללא שינוי.

**תוצאה נדרשת:**

```text
result = "OK"
assignments = [[0, 0, 2], [1, 0, 1]]
statuses = ["DONE", "MISMATCH", "WAIT"]
free_after = [0, 0, 2]
pending_after = [False, True, True]
```

---

## תרחיש 2: אפס זמן

אין זוג.

```python
free = [0, 0, 0]
```

**תוצאה נדרשת:**

```text
result = "OK"
assignments = []
statuses = ["WAIT", "WAIT", "WAIT"]
free_after = [0, 0, 0]
pending_after = [True, True, True]
```

---

## תרחיש 3: זמן מדויק

שני עובדים מתאימים בדיוק.

```python
free = [2, 0, 2]
```

**תוצאה נדרשת:**

```text
result = "OK"
assignments = [[0, 0, 2]]
statuses = ["DONE", "WAIT", "WAIT"]
free_after = [0, 0, 0]
pending_after = [False, True, True]
```

---

## תרחיש 4: עבודה שכבר הושלמה

אין הרצה חוזרת לעבודה שהושלמה.

```python
pending = [False, True, True]
```

**תוצאה נדרשת:**

```text
result = "OK"
assignments = [[1, 0, 1], [2, 0, 2]]
statuses = ["SKIP", "MISMATCH", "DONE"]
free_after = [1, 0, 3]
pending_after = [False, True, False]
```

---

## תרחיש 5: כשל עובד

זמן נצרך גם בכשל.

```python
outputs = [[7, 7, -1], [9, 8, 9], [4, -1, 4]]
```

**תוצאה נדרשת:**

```text
result = "OK"
assignments = [[0, 0, 2], [1, 0, 1]]
statuses = ["FAILED", "MISMATCH", "WAIT"]
free_after = [0, 0, 2]
pending_after = [True, True, True]
```


## סבב שני

בסבב החדש זמן העובדים מתחדש ל-4,7,3 ותוצאות עבודה 1 מתוקנות. עבודה 0 שהושלמה לא תרוץ שוב.

הריצו קודם את התרחיש הראשון. לאחריו העבירו מצב:

```python
pending = pending_after
free = [4, 7, 3]
outputs = [[7, 7, 7], [9, 9, 9], [4, -1, 4]]
```

הריצו שוב את הרכיבים ללא נתוני התחלה חדשים.

```text
result = "OK"
assignments = [[1, 0, 1], [2, 0, 2]]
statuses = ["SKIP", "DONE", "DONE"]
free_after = [0, 1, 2]
pending_after = [False, False, False]
```

## בדיקות שהצוות ממציא

הוסיפו מקרה גבול, כשל ברכיב יחיד ומקרה שבו שתי חלופות מובילות לתוצאה שונה. לפני הרצה כתבו תחזית והכינו טבלת מעקב עצמאית.
