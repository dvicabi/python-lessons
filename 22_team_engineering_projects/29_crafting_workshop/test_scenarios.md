# תרחישי קבלה

בכל תרחיש מתחילים מחדש מ-starter/scenario.py ומשנים רק את השורות המפורטות. התוצאות החיצוניות קבועות; דרך המימוש שלכם חופשית.

## תרחיש 1: שרשרת ייצור

בקשה 11 מוקדמת מדי; בקשות מאוחרות משתמשות בתוצרים.

נתוני ההתחלה ללא שינוי.

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["MATERIAL", "OK", "OK", "OK", "ENERGY", "DUPLICATE"]
inventory_after = [1, 3, 1, 0]
energy_after = 1
used_after = [12, 13, 14]
```

---

## תרחיש 2: אנרגיה בדיוק

ארבע יחידות אנרגיה מספיקות בדיוק.

```python
energy = 4
requests = [[11, 0, 2]]
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["OK"]
inventory_after = [2, 2, 2, 0]
energy_after = 0
used_after = [11]
```

---

## תרחיש 3: חומר חסר

אין צריכה של חומר חלקי.

```python
requests = [[11, 0, 4], [12, 1, 1]]
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["MATERIAL", "MATERIAL"]
inventory_after = [6, 2, 0, 0]
energy_after = 12
used_after = []
```

---

## תרחיש 4: מזהה חוזר

שום משאב אינו נצרך.

```python
used = [12]
requests = [[12, 0, 1], [13, 0, 0], [14, 3, 1]]
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["DUPLICATE", "INVALID", "INVALID"]
inventory_after = [6, 2, 0, 0]
energy_after = 12
used_after = [12]
```

---

## תרחיש 5: סדר שונה

בקשה שנייה נשענת על התוצר הראשון.

```python
requests = [[11, 0, 1], [12, 1, 1]]
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["OK", "OK"]
inventory_after = [4, 1, 0, 1]
energy_after = 7
used_after = [11, 12]
```

## סבב שני

אנרגיה מתחדשת לארבע יחידות, אך המלאי והמזהים נשמרים. בקשה 11 שנדחתה יכולה להצליח.

הריצו קודם את התרחיש הראשון. לאחריו העבירו מצב:

```python
inventory = inventory_after
used = used_after
energy = 4
requests = [[11, 1, 1], [12, 0, 1], [16, 0, 1]]
```

הריצו שוב את הרכיבים ללא נתוני התחלה חדשים.

```text
result = "OK"
statuses = ["OK", "DUPLICATE", "MATERIAL"]
inventory_after = [1, 2, 0, 1]
energy_after = 1
used_after = [12, 13, 14, 11]
```

## בדיקות שהצוות ממציא

הוסיפו מקרה גבול, כשל ברכיב יחיד ומקרה שבו שתי חלופות מובילות לתוצאה שונה. לפני הרצה כתבו תחזית והכינו טבלת מעקב עצמאית.
