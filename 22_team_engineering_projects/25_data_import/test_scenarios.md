# תרחישי קבלה

בכל תרחיש מתחילים מחדש מ-starter/scenario.py ומשנים רק את השורות המפורטות. התוצאות החיצוניות קבועות; דרך המימוש שלכם חופשית.

## תרחיש 1: קובץ מעורב

שורות חוקיות, כפולות ופסולות.

נתוני ההתחלה ללא שינוי.

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["OK", "OK", "DUPLICATE", "FUNDS", "UNKNOWN", "DUPLICATE", "OK"]
balances_after = [5, 7]
used_after = [90, 91, 92, 95]
accepted = 3
```

---

## תרחיש 2: אפס

יתרה בדיוק אפס חוקית.

```python
rows = [[91, 10, -8]]
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["OK"]
balances_after = [0, 4]
used_after = [90, 91]
accepted = 1
```

---

## תרחיש 3: שדות פסולים

אין שינוי.

```python
rows = [[0, 10, 5], [91, 10, 0], [92, 99, 2]]
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["INVALID", "INVALID", "UNKNOWN"]
balances_after = [8, 4]
used_after = [90]
accepted = 0
```

---

## תרחיש 4: ניסיון חוזר

מזהה שנדחה נשאר זמין.

```python
rows = [[91, 10, -9], [91, 10, 2], [91, 20, 4]]
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["FUNDS", "OK", "DUPLICATE"]
balances_after = [10, 4]
used_after = [90, 91]
accepted = 1
```

---

## תרחיש 5: קובץ ריק

אין עסקאות.

```python
rows = []
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = []
balances_after = [8, 4]
used_after = [90]
accepted = 0
```

## סבב שני

93 נדחתה בסבב הראשון, 95 כבר נקלטה, 96 מביאה יתרה לאפס.

הריצו קודם את התרחיש הראשון. לאחריו העבירו מצב:

```python
balances = balances_after
used = used_after
rows = [[93, 10, -4], [95, 20, 1], [96, 20, -7]]
```

הריצו שוב את הרכיבים ללא נתוני התחלה חדשים.

```text
result = "OK"
statuses = ["OK", "DUPLICATE", "OK"]
balances_after = [1, 0]
used_after = [90, 91, 92, 95, 93, 96]
accepted = 2
```

## בדיקות שהצוות ממציא

הוסיפו מקרה גבול, כשל ברכיב יחיד ומקרה שבו שתי חלופות מובילות לתוצאה שונה. לפני הרצה כתבו תחזית והכינו טבלת מעקב עצמאית.
