# תרחישי קבלה

בכל תרחיש מתחילים מחדש מ-starter/scenario.py ומשנים רק את השורות המפורטות. התוצאות החיצוניות קבועות; דרך המימוש שלכם חופשית.

## תרחיש 1: הקצאה מעורבת

ממלאים תא קטן לפני גדול.

נתוני ההתחלה ללא שינוי.

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["OK", "OK", "OK", "FULL", "DUPLICATE", "INVALID"]
assigned = [1, 3, 0, -1, -1, -1]
occupied_after = [83, 81, 80, 82]
used_after = [80, 81, 82, 83]
```

---

## תרחיש 2: שוויון

תאים 2 ו-3 באותו גודל.

```python
occupied = [0, 0, 0, 0]
requests = [[81, 2]]
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["OK"]
assigned = [2]
occupied_after = [0, 0, 81, 0]
used_after = [80, 81]
```

---

## תרחיש 3: אין מקום

אף תא לא פנוי.

```python
occupied = [90, 91, 80, 92]
requests = [[81, 1]]
used = [80, 90, 91, 92]
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["FULL"]
assigned = [-1]
occupied_after = [90, 91, 80, 92]
used_after = [80, 90, 91, 92]
```

---

## תרחיש 4: כפילות

מזהה ישן או חדש שכבר נקלט.

```python
requests = [[80, 1], [81, 1], [81, 2]]
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["DUPLICATE", "OK", "DUPLICATE"]
assigned = [-1, 1, -1]
occupied_after = [0, 81, 80, 0]
used_after = [80, 81]
```

---

## תרחיש 5: חבילה גדולה

אין תא גדול נוסף.

```python
requests = [[81, 3], [82, 3], [83, 2]]
```

**תוצאה נדרשת:**

```text
result = "OK"
statuses = ["OK", "FULL", "OK"]
assigned = [0, -1, 3]
occupied_after = [81, 0, 80, 83]
used_after = [80, 81, 83]
```

## סבב שני

כל התאים מלאים אחרי הסבב הראשון; מזהה קודם נדחה ככפול וחדש נדחה מחוסר מקום.

הריצו קודם את התרחיש הראשון. לאחריו העבירו מצב:

```python
occupied = occupied_after
used = used_after
requests = [[81, 1], [86, 1]]
```

הריצו שוב את הרכיבים ללא נתוני התחלה חדשים.

```text
result = "OK"
statuses = ["DUPLICATE", "FULL"]
assigned = [-1, -1]
occupied_after = [83, 81, 80, 82]
used_after = [80, 81, 82, 83]
```

## בדיקות שהצוות ממציא

הוסיפו מקרה גבול, כשל ברכיב יחיד ומקרה שבו שתי חלופות מובילות לתוצאה שונה. לפני הרצה כתבו תחזית והכינו טבלת מעקב עצמאית.
