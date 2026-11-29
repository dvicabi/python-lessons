# תרחישי קבלה

בכל תרחיש מתחילים מחדש מ-starter/scenario.py ומשנים רק את השורות המפורטות. התוצאות החיצוניות קבועות; דרך המימוש שלכם חופשית.

## תרחיש 1: רצף רגיל

היוצר הראשון בדירוג זהה ליוצר האחרון, ולכן בוחרים קטע 2.

נתוני ההתחלה ללא שינוי.

**תוצאה נדרשת:**

```text
result = "OK"
selected = [2, 1]
minutes_after = 1
played_after = [4, 2, 1]
last_artist_after = 1
```

---

## תרחיש 2: ללא יוצר קודם

בשוויון קטע 1 קצר יותר מקטע 0.

```python
last_artist = -1
```

**תוצאה נדרשת:**

```text
result = "OK"
selected = [1, 2]
minutes_after = 1
played_after = [4, 1, 2]
last_artist_after = 2
```

---

## תרחיש 3: זמן קצר

רק קטע באורך 2 מתאים.

```python
budget = 2
```

**תוצאה נדרשת:**

```text
result = "OK"
selected = [3]
minutes_after = 0
played_after = [4, 3]
last_artist_after = 3
```

---

## תרחיש 4: כל הקטעים נבחרו בעבר

היסטוריה נשמרת.

```python
played = [0, 1, 2, 3, 4]
```

**תוצאה נדרשת:**

```text
result = "OK"
selected = []
minutes_after = 9
played_after = [0, 1, 2, 3, 4]
last_artist_after = 1
```

---

## תרחיש 5: הגבלת אורך

מותר לבחור קטע יחיד.

```python
limit = 1
```

**תוצאה נדרשת:**

```text
result = "OK"
selected = [2]
minutes_after = 4
played_after = [4, 2]
last_artist_after = 2
```

## סבב שני

זמן חדש של שש יחידות, היסטוריה ויוצר אחרון נשמרים. קטע 3 מפריד בין קטעים של יוצר 1.

הריצו קודם את התרחיש הראשון. לאחריו העבירו מצב:

```python
played = played_after
last_artist = last_artist_after
budget = 6
```

הריצו שוב את הרכיבים ללא נתוני התחלה חדשים.

```text
result = "OK"
selected = [3, 0]
minutes_after = 0
played_after = [4, 2, 1, 3, 0]
last_artist_after = 1
```

## בדיקות שהצוות ממציא

הוסיפו מקרה גבול, כשל ברכיב יחיד ומקרה שבו שתי חלופות מובילות לתוצאה שונה. לפני הרצה כתבו תחזית והכינו טבלת מעקב עצמאית.
