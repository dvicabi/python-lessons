# תרחישי קבלה

בכל תרחיש מתחילים מחדש מ-starter/scenario.py ומשנים רק את השורות המפורטות. התוצאות החיצוניות קבועות; דרך המימוש שלכם חופשית.

## תרחיש 1: עריכה מלאה

שתי שורות תואמות.

נתוני ההתחלה ללא שינוי.

**תוצאה נדרשת:**

```text
result = "OK"
lines_after = ["X", "Y", "C"]
versions_after = [3, 2, 3]
used_after = [10, 11]
changed = 2
```

---

## תרחיש 2: גרסה ישנה

שורה שנייה אינה תואמת.

```python
patch = [[0, 2, "X"], [1, 0, "Y"]]
```

**תוצאה נדרשת:**

```text
result = "CONFLICT"
lines_after = ["A", "B", "C"]
versions_after = [2, 1, 3]
used_after = [10]
changed = 0
```

---

## תרחיש 3: הרשאה חסרה

שורה 2 לא מורשית.

```python
patch = [[2, 3, "Z"]]
```

**תוצאה נדרשת:**

```text
result = "PERMISSION"
lines_after = ["A", "B", "C"]
versions_after = [2, 1, 3]
used_after = [10]
changed = 0
```

---

## תרחיש 4: כפילות

אותה שורה פעמיים.

```python
patch = [[0, 2, "X"], [0, 2, "Y"]]
```

**תוצאה נדרשת:**

```text
result = "PATCH"
lines_after = ["A", "B", "C"]
versions_after = [2, 1, 3]
used_after = [10]
changed = 0
```

---

## תרחיש 5: מזהה חוזר

בקשה כפולה.

```python
request_id = 10
```

**תוצאה נדרשת:**

```text
result = "REQUEST"
lines_after = ["A", "B", "C"]
versions_after = [2, 1, 3]
used_after = [10]
changed = 0
```

---

## תרחיש 6: משתמש שני

הרשאה שונה.

```python
user = 102
patch = [[2, 3, "Z"]]
```

**תוצאה נדרשת:**

```text
result = "OK"
lines_after = ["A", "B", "Z"]
versions_after = [2, 1, 4]
used_after = [10, 11]
changed = 1
```

## סבב שני

משתמש שני שולח שינוי לפי גרסה ישנה. החבילה כולה נדחית.

הריצו קודם את התרחיש הראשון. לאחריו העבירו מצב:

```python
lines = lines_after
versions = versions_after
used = used_after
user = 102
request_id = 12
patch = [[1, 1, "W"], [2, 3, "Z"]]
```

הריצו שוב את הרכיבים ללא נתוני התחלה חדשים.

```text
result = "CONFLICT"
lines_after = ["X", "Y", "C"]
versions_after = [3, 2, 3]
used_after = [10, 11]
changed = 0
```

## בדיקות שהצוות ממציא

הוסיפו מקרה גבול, כשל ברכיב יחיד ומקרה שבו שתי חלופות מובילות לתוצאה שונה. לפני הרצה כתבו תחזית והכינו טבלת מעקב עצמאית.
