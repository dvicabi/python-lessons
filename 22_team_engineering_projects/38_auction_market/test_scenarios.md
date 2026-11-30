# תרחישי קבלה

בכל תרחיש מתחילים מחדש מ-starter/scenario.py ומשנים רק את השורות המפורטות. התוצאות החיצוניות קבועות; דרך המימוש שלכם חופשית.

## תרחיש 1: מכרז רגיל

הצעה 92 זוכה ראשונה; הצעה 91 לא נכנסת בכמות שלמה.

נתוני ההתחלה ללא שינוי.

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["STOCK", "WON", "WON", "STOCK", "RESERVE", "DUPLICATE", "WON"]
ranking = [1, 0, 2, 3, 6]
inventory_after = [0, 0]
balances_after = [6, 3, 6]
used_after = [90, 92, 93, 96]
revenue = 26
```

---

## תרחיש 2: מחיר מינימום מדויק

שוויון למחיר מינימום חוקי.

```python
bids = [[91, 0, 0, 1, 3]]
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["WON"]
ranking = [0]
inventory_after = [2, 2]
balances_after = [17, 15, 6]
used_after = [90, 91]
revenue = 3
```

---

## תרחיש 3: תקציב חסר

הצעה יקרה נדחית אך הבאה יכולה להצליח.

```python
bids = [[91, 2, 0, 2, 4], [92, 2, 0, 1, 3]]
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["FUNDS", "WON"]
ranking = [0, 1]
inventory_after = [2, 2]
balances_after = [20, 15, 3]
used_after = [90, 92]
revenue = 3
```

---

## תרחיש 4: שוויון מחיר

שורה מוקדמת זוכה בשוויון.

```python
inventory = [1, 2]
bids = [[91, 0, 0, 1, 5], [92, 1, 0, 1, 5]]
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["WON", "STOCK"]
ranking = [0, 1]
inventory_after = [0, 2]
balances_after = [15, 15, 6]
used_after = [90, 91]
revenue = 5
```

---

## תרחיש 5: קלט פסול וכפול

מזהה פסול לא חוסם ניסיון חוקי.

```python
bids = [[91, -1, 0, 1, 4], [91, 0, 0, 1, 4], [91, 0, 0, 1, 5], [90, 0, 1, 1, 5]]
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["INVALID", "WON", "DUPLICATE", "DUPLICATE"]
ranking = [1]
inventory_after = [2, 2]
balances_after = [16, 15, 6]
used_after = [90, 91]
revenue = 4
```


## סבב שני

מלאי פריט 0 מתחדש לשתי יחידות. יתרות והיסטוריה נשמרות; מזהה 91 שלא זכה יכול לחזור.

הריצו קודם את התרחיש הראשון. לאחריו העבירו מצב:

```python
balances = balances_after
used = used_after
inventory = [2, 0]
bids = [[91, 0, 0, 1, 4], [92, 1, 0, 1, 6], [97, 2, 0, 1, 5]]
```

הריצו שוב את הרכיבים ללא נתוני התחלה חדשים.

```text
result = "OK"
statuses = ["WON", "DUPLICATE", "WON"]
ranking = [2, 0]
inventory_after = [0, 0]
balances_after = [2, 3, 1]
used_after = [90, 92, 93, 96, 97, 91]
revenue = 9
```

## בדיקות שהצוות ממציא

הוסיפו מקרה גבול, כשל ברכיב יחיד ומקרה שבו שתי חלופות מובילות לתוצאה שונה. לפני הרצה כתבו תחזית והכינו טבלת מעקב עצמאית.
