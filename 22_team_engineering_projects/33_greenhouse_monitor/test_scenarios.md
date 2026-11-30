# תרחישי קבלה

בכל תרחיש מתחילים מחדש מ-starter/scenario.py ומשנים רק את השורות המפורטות. התוצאות החיצוניות קבועות; דרך המימוש שלכם חופשית.

## תרחיש 1: סבב מעורב

אזור 0 צורך 2 מים ו-3 אנרגיה.

נתוני ההתחלה ללא שינוי.

**תוצאה נדרשת:**

```text
result = "OK"
reading_status = ["ACCEPT", "ACCEPT", "OLD", "INVALID"]
actions = ["OK", "WATER", "NO_DATA"]
last_after = [2, 3, -1]
moisture_after = [20, 25, 0]
temp_after = [40, 30, 0]
water_after = 1
power_after = 1
```

---

## תרחיש 2: גבולות מדידה

ערכי הסף עצמם אינם דורשים טיפול.

```python
readings = [[0, 1, 30, 35], [2, 1, 100, 0]]
```

**תוצאה נדרשת:**

```text
result = "OK"
reading_status = ["ACCEPT", "ACCEPT"]
actions = ["IDLE", "IDLE", "IDLE"]
last_after = [1, 0, 1]
moisture_after = [30, 40, 100]
temp_after = [35, 30, 0]
water_after = 3
power_after = 4
```

---

## תרחיש 3: כשל אנרגיה

אין צריכת מים באזור שנכשל באנרגיה.

```python
power = 2
```

**תוצאה נדרשת:**

```text
result = "OK"
reading_status = ["ACCEPT", "ACCEPT", "OLD", "INVALID"]
actions = ["POWER", "OK", "NO_DATA"]
last_after = [2, 3, -1]
moisture_after = [20, 25, 0]
temp_after = [40, 30, 0]
water_after = 1
power_after = 1
```

---

## תרחיש 4: אין מדידות

נשמר המצב הקודם.

```python
readings = []
```

**תוצאה נדרשת:**

```text
result = "OK"
reading_status = []
actions = ["IDLE", "IDLE", "NO_DATA"]
last_after = [0, 0, -1]
moisture_after = [40, 40, 0]
temp_after = [30, 30, 0]
water_after = 3
power_after = 4
```

---

## תרחיש 5: מדידה ישנה

אין שינוי לפי נתונים ישנים.

```python
readings = [[0, 0, 1, 50], [1, -1, 20, 20]]
```

**תוצאה נדרשת:**

```text
result = "OK"
reading_status = ["OLD", "INVALID"]
actions = ["IDLE", "IDLE", "NO_DATA"]
last_after = [0, 0, -1]
moisture_after = [40, 40, 0]
temp_after = [30, 30, 0]
water_after = 3
power_after = 4
```


## סבב שני

בסבב חדש מתקבלות מדידות לחות תקינה באזור 0 ודרישת קירור באזור 2. המשאבים שנשארו נשמרים.

הריצו קודם את התרחיש הראשון. לאחריו העבירו מצב:

```python
last_time = last_after
moisture = moisture_after
temp = temp_after
water = water_after
power = power_after
readings = [[0, 5, 50, 30], [2, 6, 40, 40]]
```

הריצו שוב את הרכיבים ללא נתוני התחלה חדשים.

```text
result = "OK"
reading_status = ["ACCEPT", "ACCEPT"]
actions = ["IDLE", "WATER", "POWER"]
last_after = [5, 3, 6]
moisture_after = [50, 25, 40]
temp_after = [30, 30, 40]
water_after = 1
power_after = 1
```

## בדיקות שהצוות ממציא

הוסיפו מקרה גבול, כשל ברכיב יחיד ומקרה שבו שתי חלופות מובילות לתוצאה שונה. לפני הרצה כתבו תחזית והכינו טבלת מעקב עצמאית.
