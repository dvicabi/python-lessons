# תרחישי קבלה

בכל תרחיש מתחילים מחדש מ-starter/scenario.py ומשנים רק את השורות המפורטות. התוצאות החיצוניות קבועות; דרך המימוש שלכם חופשית.

## תרחיש 1: תיק פעילויות מיטבי

פעילויות 0 ו-1 חולקות מנחה ולכן חייבות חלונות שונים.

נתוני ההתחלה ללא שינוי.

**תוצאה נדרשת:**

```text
result = "OK"
selected = [[1, 0], [0, 0], [-1, -1]]
total_value = 15
total_cost = 8
active_after = [False, False, True]
rooms_after = [[False, False], [True, True]]
equipment_after = [1, 1]
budget_after = 1
speaker_after = [[1, 1], [1, 0]]
```

---

## תרחיש 2: תקציב גבוה

0 ו-2 נותנות ערך גבוה יותר.

```python
budget = 10
```

**תוצאה נדרשת:**

```text
result = "OK"
selected = [[0, 0], [-1, -1], [1, 1]]
total_value = 18
total_cost = 10
active_after = [False, True, False]
rooms_after = [[False, True], [True, False]]
equipment_after = [1, 0]
budget_after = 0
speaker_after = [[1, 0], [2, 1]]
```

---

## תרחיש 3: תקציב 6

פעילות 2 בעלת ערך הגבוה ביותר לבדה.

```python
budget = 6
```

**תוצאה נדרשת:**

```text
result = "OK"
selected = [[-1, -1], [-1, -1], [0, 1]]
total_value = 10
total_cost = 6
active_after = [True, True, False]
rooms_after = [[True, True], [False, True]]
equipment_after = [0, 3]
budget_after = 0
speaker_after = [[2, 0]]
```

---

## תרחיש 4: ציוד בחלון אחד

חלון 0 לא מתאים.

```python
equipment_free = [0, 3]
```

**תוצאה נדרשת:**

```text
result = "OK"
selected = [[-1, -1], [-1, -1], [1, 1]]
total_value = 10
total_cost = 6
active_after = [True, True, False]
rooms_after = [[True, True], [True, False]]
equipment_after = [0, 0]
budget_after = 3
speaker_after = [[2, 1]]
```

---

## תרחיש 5: אין פעילויות

תוכנית ריקה חוקית.

```python
active = [False, False, False]
```

**תוצאה נדרשת:**

```text
result = "NONE"
selected = [[-1, -1], [-1, -1], [-1, -1]]
total_value = 0
total_cost = 0
active_after = [False, False, False]
rooms_after = [[True, True], [True, True]]
equipment_after = [3, 3]
budget_after = 9
speaker_after = []
```


## סבב שני

הלקוח מוסיף תקציב ל-6 וציוד חדש לחלון 0. שתי פעילויות קודמות נשארות משובצות; רק הפעילות השלישית עדיין פעילה. שיבוצי המנחים הקודמים נשמרים ואינם נדרסים.

הריצו קודם את התרחיש הראשון. לאחריו העבירו מצב:

```python
active = active_after
room_free = rooms_after
speaker_bookings = speaker_after
budget = 6
equipment_free = [3, 1]
```

הריצו שוב את הרכיבים ללא נתוני התחלה חדשים.

```text
result = "OK"
selected = [[-1, -1], [-1, -1], [0, 1]]
total_value = 10
total_cost = 6
active_after = [False, False, False]
rooms_after = [[False, False], [False, True]]
equipment_after = [0, 1]
budget_after = 0
speaker_after = [[1, 1], [1, 0], [2, 0]]
```

## בדיקות שהצוות ממציא

הוסיפו מקרה גבול, כשל ברכיב יחיד ומקרה שבו שתי חלופות מובילות לתוצאה שונה. לפני הרצה כתבו תחזית והכינו טבלת מעקב עצמאית.
