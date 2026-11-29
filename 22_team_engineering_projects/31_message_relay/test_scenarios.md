# תרחישי קבלה

בכל תרחיש מתחילים מחדש מ-starter/scenario.py ומשנים רק את השורות המפורטות. התוצאות החיצוניות קבועות; דרך המימוש שלכם חופשית.

## תרחיש 1: מסירה ואישור חוזר

אישור חוזר להודעה 91 אינו צורך מקום.

נתוני ההתחלה ללא שינוי.

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["WAIT_ACK", "ACKED", "ACKED", "FULL", "CONFLICT", "ACKED"]
free_after = [0, 0]
stored_after = [[90, 0, 2], [91, 0, 3], [92, 1, 4], [94, 0, 2]]
confirmed_after = [90, 92, 91, 94]
```

---

## תרחיש 2: מקום מדויק

קיבולת מספיקה בדיוק.

```python
requests = [[91, 10, 5, 1]]
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["ACKED"]
free_after = [0, 4]
stored_after = [[90, 0, 2], [91, 0, 5]]
confirmed_after = [90, 91]
```

---

## תרחיש 3: אישור חסר

שמירה אחת גם כאשר אישור לא הגיע פעמיים.

```python
requests = [[91, 20, 2, 0], [91, 20, 2, 0]]
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["WAIT_ACK", "WAIT_ACK"]
free_after = [5, 2]
stored_after = [[90, 0, 2], [91, 1, 2]]
confirmed_after = [90]
```

---

## תרחיש 4: נתונים שגויים

אין שינוי.

```python
requests = [[0, 10, 1, 1], [91, 99, 1, 1], [92, 10, 0, 1], [93, 20, 1, 2]]
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["INVALID", "UNKNOWN", "INVALID", "INVALID"]
free_after = [5, 4]
stored_after = [[90, 0, 2]]
confirmed_after = [90]
```

---

## תרחיש 5: התנגשות מזהה

מזהה קיים מותר רק למסירה זהה.

```python
requests = [[90, 20, 2, 1], [90, 10, 3, 1], [90, 10, 2, 0]]
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["CONFLICT", "CONFLICT", "ACKED"]
free_after = [5, 4]
stored_after = [[90, 0, 2]]
confirmed_after = [90]
```

## סבב שני

תיבות מלאות. ניסיון זהה שכבר אושר מצליח בלי מקום חדש; הודעה חדשה נדחית.

הריצו קודם את התרחיש הראשון. לאחריו העבירו מצב:

```python
free = free_after
stored = stored_after
confirmed = confirmed_after
requests = [[91, 10, 3, 1], [93, 10, 3, 1], [92, 20, 4, 0]]
```

הריצו שוב את הרכיבים ללא נתוני התחלה חדשים.

```text
result = "OK"
statuses = ["ACKED", "FULL", "ACKED"]
free_after = [0, 0]
stored_after = [[90, 0, 2], [91, 0, 3], [92, 1, 4], [94, 0, 2]]
confirmed_after = [90, 92, 91, 94]
```

## בדיקות שהצוות ממציא

הוסיפו מקרה גבול, כשל ברכיב יחיד ומקרה שבו שתי חלופות מובילות לתוצאה שונה. לפני הרצה כתבו תחזית והכינו טבלת מעקב עצמאית.
