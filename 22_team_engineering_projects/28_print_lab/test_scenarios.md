# תרחישי קבלה

בכל תרחיש מתחילים מחדש מ-starter/scenario.py ומשנים רק את השורות המפורטות. התוצאות החיצוניות קבועות; דרך המימוש שלכם חופשית.

## תרחיש 1: תור מעורב

עבודה 23 חסרה נייר.

נתוני ההתחלה ללא שינוי.

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["OK", "OK", "PAPER", "OK"]
assigned = [2, 0, -1, 0]
paper_after = 1
time_after = [3, 14, 4]
ink_after = [3, 12, 2]
used_after = [21, 22, 24]
```

---

## תרחיש 2: נייר בדיוק

שני דפים מספיקים לארבעה עמודים דו צדדיים.

```python
paper = 2
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["OK", "PAPER", "PAPER", "PAPER"]
assigned = [2, -1, -1, -1]
paper_after = 0
time_after = [10, 14, 4]
ink_after = [10, 12, 2]
used_after = [21]
```

---

## תרחיש 3: אין צבע

צבע נדחה בלי לצרוך דפים.

```python
color_cap = [False, False, False]
jobs = [[21, 4, 1, 1], [22, 5, 0, 0]]
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["PRINTER", "OK"]
assigned = [-1, 0]
paper_after = 4
time_after = [5, 14, 8]
ink_after = [5, 12, 10]
used_after = [22]
```

---

## תרחיש 4: דיו בדיוק

עיגול דפים כלפי מעלה ודיו 10 בדיוק.

```python
jobs = [[21, 5, 1, 1]]
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["OK"]
assigned = [2]
paper_after = 6
time_after = [10, 14, 3]
ink_after = [10, 12, 0]
used_after = [21]
```

---

## תרחיש 5: מזהה חוזר וקלט פסול

שום משאב לא נצרך.

```python
used = [21]
jobs = [[21, 4, 1, 1], [22, 0, 0, 0], [23, 3, 2, 0]]
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["DUPLICATE", "INVALID", "INVALID"]
assigned = [-1, -1, -1]
paper_after = 9
time_after = [10, 14, 8]
ink_after = [10, 12, 10]
used_after = [21]
```

## סבב שני

נשאר דף אחד: עבודה 23 עם שלושה עמודים דו צדדיים עדיין לא אפשרית; עבודה 25 של שני עמודים נכנסת.

הריצו קודם את התרחיש הראשון. לאחריו העבירו מצב:

```python
paper = paper_after
time_free = time_after
ink = ink_after
used = used_after
jobs = [[23, 3, 1, 1], [25, 2, 0, 1]]
```

הריצו שוב את הרכיבים ללא נתוני התחלה חדשים.

```text
result = "OK"
statuses = ["PAPER", "OK"]
assigned = [-1, 0]
paper_after = 0
time_after = [1, 14, 4]
ink_after = [1, 12, 2]
used_after = [21, 22, 24, 25]
```

## בדיקות שהצוות ממציא

הוסיפו מקרה גבול, כשל ברכיב יחיד ומקרה שבו שתי חלופות מובילות לתוצאה שונה. לפני הרצה כתבו תחזית והכינו טבלת מעקב עצמאית.
