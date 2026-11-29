# תרחישי קבלה

בכל תרחיש מתחילים מחדש מ-starter/scenario.py ומשנים רק את השורות המפורטות. התוצאות החיצוניות קבועות; דרך המימוש שלכם חופשית.

## תרחיש 1: דוחות מעורבים

חלופה 30 אינה עומדת בסף למרות שיעור גולמי גבוה.

נתוני ההתחלה ללא שינוי.

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["OK", "OK", "OK", "DUPLICATE", "UNKNOWN", "INVALID"]
selected = 1
rates = [200, 250, -1]
impressions_after = [20, 20, 5]
clicks_after = [9, 8, 3]
conversions_after = [4, 5, 2]
costs_after = [20, 17, 4]
seen_after = [90, 91, 92, 93]
```

---

## תרחיש 2: בלי דוחות

אין חלופה כשירה.

```python
rows = []
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = []
selected = -1
rates = [-1, -1, -1]
impressions_after = [10, 8, 0]
clicks_after = [4, 3, 0]
conversions_after = [2, 1, 0]
costs_after = [10, 5, 0]
seen_after = [90]
```

---

## תרחיש 3: סף מדויק

20 חשיפות מספיקות.

```python
minimum = 20
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["OK", "OK", "OK", "DUPLICATE", "UNKNOWN", "INVALID"]
selected = 1
rates = [200, 250, -1]
impressions_after = [20, 20, 5]
clicks_after = [9, 8, 3]
conversions_after = [4, 5, 2]
costs_after = [20, 17, 4]
seen_after = [90, 91, 92, 93]
```

---

## תרחיש 4: סף גבוה

נתונים נקלטים גם אם אין מועמד.

```python
minimum = 21
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["OK", "OK", "OK", "DUPLICATE", "UNKNOWN", "INVALID"]
selected = -1
rates = [-1, -1, -1]
impressions_after = [20, 20, 5]
clicks_after = [9, 8, 3]
conversions_after = [4, 5, 2]
costs_after = [20, 17, 4]
seen_after = [90, 91, 92, 93]
```

---

## תרחיש 5: שובר שוויון בעלות

שיעורים שווים; חלופה 20 זולה יותר להמרה.

```python
rows = [[91, 10, 10, 4, 2, 10], [92, 20, 12, 5, 3, 10]]
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["OK", "OK"]
selected = 1
rates = [200, 200, -1]
impressions_after = [20, 20, 0]
clicks_after = [8, 8, 0]
conversions_after = [4, 4, 0]
costs_after = [20, 15, 0]
seen_after = [90, 91, 92]
```

## סבב שני

דוח 91 חוזר; דוח חדש לחלופה 30 מעביר אותה את הסף והיא מובילה.

הריצו קודם את התרחיש הראשון. לאחריו העבירו מצב:

```python
impressions = impressions_after
clicks = clicks_after
conversions = conversions_after
costs = costs_after
seen = seen_after
rows = [[91, 10, 10, 5, 2, 10], [96, 30, 15, 8, 5, 8]]
```

הריצו שוב את הרכיבים ללא נתוני התחלה חדשים.

```text
result = "OK"
statuses = ["DUPLICATE", "OK"]
selected = 2
rates = [200, 250, 350]
impressions_after = [20, 20, 20]
clicks_after = [9, 8, 11]
conversions_after = [4, 5, 7]
costs_after = [20, 17, 12]
seen_after = [90, 91, 92, 93, 96]
```

## בדיקות שהצוות ממציא

הוסיפו מקרה גבול, כשל ברכיב יחיד ומקרה שבו שתי חלופות מובילות לתוצאה שונה. לפני הרצה כתבו תחזית והכינו טבלת מעקב עצמאית.
