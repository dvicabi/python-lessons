# תרחישי קבלה

בכל תרחיש מתחילים מחדש מ-starter/scenario.py ומשנים רק את השורות המפורטות. התוצאות החיצוניות קבועות; דרך המימוש שלכם חופשית.

## תרחיש 1: חידוש ושימוש

חידוש לאחר תפוגה ושימוש במלוא המכסה.

נתוני ההתחלה ללא שינוי.

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["EXPIRED", "RENEWED", "USED", "DUPLICATE", "FUNDS", "USED", "QUOTA"]
credits_after = [6, 8]
expires_after = [10, 9]
remaining_after = [0, 0]
used_after = [90, 92, 93, 95]
charged = 6
consumed = 7
```

---

## תרחיש 2: חידוש לפני תפוגה

הארכה מתחילה מהתפוגה הקיימת.

```python
events = [[91, 10, 1, 0]]
today = 3
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["RENEWED"]
credits_after = [6, 8]
expires_after = [10, 9]
remaining_after = [4, 3]
used_after = [90, 91]
charged = 6
consumed = 0
```

---

## תרחיש 3: שימוש בדיוק במכסה

מכסה אפס אחרי שימוש חוקי.

```python
today = 4
events = [[91, 10, 2, 2]]
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["USED"]
credits_after = [12, 8]
expires_after = [5, 9]
remaining_after = [0, 3]
used_after = [90, 91]
charged = 0
consumed = 2
```

---

## תרחיש 4: קלט פסול

אין שינוי.

```python
events = [[91, 10, 1, 1], [92, 99, 2, 1], [90, 20, 2, 1]]
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["INVALID", "UNKNOWN", "DUPLICATE"]
credits_after = [12, 8]
expires_after = [5, 9]
remaining_after = [2, 3]
used_after = [90]
charged = 0
consumed = 0
```

---

## תרחיש 5: יתרה בדיוק

גבייה עד אפס מותרת.

```python
credits = [6, 8]
events = [[91, 10, 1, 0]]
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["RENEWED"]
credits_after = [0, 8]
expires_after = [10, 9]
remaining_after = [4, 3]
used_after = [90, 91]
charged = 6
consumed = 0
```


## סבב שני

היום מתקדם ל-10. המזהים והמצב נשמרים. לקוח 10 יכול לחדש פעם נוספת ביתרה שנותרה.

הריצו קודם את התרחיש הראשון. לאחריו העבירו מצב:

```python
credits = credits_after
expires = expires_after
remaining = remaining_after
used = used_after
today = 10
events = [[97, 10, 1, 0], [98, 10, 2, 2], [95, 20, 2, 3]]
```

הריצו שוב את הרכיבים ללא נתוני התחלה חדשים.

```text
result = "OK"
statuses = ["RENEWED", "USED", "DUPLICATE"]
credits_after = [0, 8]
expires_after = [15, 9]
remaining_after = [2, 0]
used_after = [90, 92, 93, 95, 97, 98]
charged = 6
consumed = 2
```

## בדיקות שהצוות ממציא

הוסיפו מקרה גבול, כשל ברכיב יחיד ומקרה שבו שתי חלופות מובילות לתוצאה שונה. לפני הרצה כתבו תחזית והכינו טבלת מעקב עצמאית.
