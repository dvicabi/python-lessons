<div dir="rtl">

# מבחן דוגמה 003: פייתון

**נושא:** כתיבת קוד בפייתון

**רמה:** מתקדם

**מספר שאלות:** 4

**ניקוד:** 100 נקודות

[המבחן הקודם](exam_002.md) | [כל מבחני הדוגמה](README.md) | [המבחן הבא](exam_004.md) | [לפתרון המלא](solution_003.md) | [רמזים ודרכי פתרון](guide_003.md)

---

## הנחיות כלליות

1. פתרו את כל השאלות בקובץ <span dir="ltr"><code>Python</code></span> נפרד.

   השתמשו בחתימות הפונקציות הנתונות, ללא שינוי השמות או מספר הפרמטרים.

2. מותר להוסיף פונקציות עזר.

   בדיקות יש לבצע מתוך הפונקציה <span dir="ltr"><code>main</code></span> בלבד.

3. אין לכתוב קוד מחוץ לפונקציות.

   קוד מחוץ לפונקציות יגרור הפחתה של 5 נקודות.

4. פונקציות עזר לבדיקות יזומנו מתוך <span dir="ltr"><code>main</code></span> בלבד.

   פונקציות עזר לפתרון שאלה יזומנו מתוך פתרון השאלה.

5. קוד שאינו רץ יקבל לכל היותר 75% מניקוד השאלה.

   הקפידו גם על בהירות ויעילות.

6. שמרו את הקוד באופן קבוע ובדקו את פעולתו לפני ההגשה.

---

## שאלה 1: רקורסיה (20 נקודות)

<div dir="ltr">

```python
def reverse_text(the_text):
```

</div>

הפונקציה מקבלת מחרוזת ומדפיסה אותה מהסוף להתחלה, כאשר בין כל שני תווים יש פסיק, ללא שימוש במבני נתונים נוספים (רשימות, מחרוזות נוספות וכדומה).

### דוגמאות

<div dir="ltr">

```text
Input:  koala
Output: a,l,a,o,k

Input:  Koalas are great!
Output: !,t,a,e,r,g, ,e,r,a, ,s,a,l,a,o,K
```

</div>

שימו לב לתווי הרווח המופיעים בפלט.

אין להוסיף פסיק לאחר התו האחרון או רווח מיותר בקצה הפלט.

מותר ורצוי לכתוב פונקציות עזר רקורסיביות במידת הצורך.

פתרון לא רקורסיבי יקבל 0; שימוש במבני נתונים נוספים יזכה במחצית הניקוד בלבד.

---

## שאלה 2: מחרוזות (15 נקודות)

<div dir="ltr">

```python
def lemmatized_words(sentence):
```

</div>

הפונקציה מקבלת משפט ומחזירה רשימה של כל המילים באותו סדר, לאחר הפיכתן לצורתן הבסיסית לפי הכללים הבאים:

- הסרת סיומת <span dir="ltr"><code>s</code></span>.

<div dir="ltr">

```text
cats -> cat
```

</div>

- הסרת סיומת <span dir="ltr"><code>ed</code></span>.

<div dir="ltr">

```text
played -> play
```

</div>

- הסרת סיומת <span dir="ltr"><code>ing</code></span>.

<div dir="ltr">

```text
playing -> play
```

</div>

ניתן להניח שנדרשות רק ההמרות האלו, גם אם באנגלית קיימים כללי דקדוק נוספים.

כל מילה שאינה מתאימה לכללים תישאר ללא שינוי.

<div dir="ltr">

```python
sentence = "The cats love playing in the sand but yesterday played with dogs"

words = ["The", "cat", "love", "play", "in", "the", "sand",
         "but", "yesterday", "play", "with", "dog"]
```

</div>

יש להשתמש באופן מיטבי בפונקציות המובנות של <span dir="ltr"><code>string</code></span>.

פתרון שאינו עושה שימוש מיטבי בהן יקבל ניקוד חלקי.

---

## שאלה 3: מטריצות (35 נקודות)

פנייה לאיברי רשימת רשימות נעשית באמצעות שני אינדקסים: שורה ועמודה.

נגדיר פנייה יחידנית כאינדקס של האיבר אילו כל השורות היו מחוברות לרשימה חד ממדית אחת, לפי סדר השורות.

<div dir="ltr">

```python
numbers = [[10, 20, 30], [40, 50, 60, 70], [80]]
```

</div>

הפנייה היחידנית 5 מתייחסת לערך 60.

### סעיף א (15 נקודות)

<div dir="ltr">

```python
def get_index_from_single_value(numbers, index):
```

</div>

הפונקציה מקבלת רשימת רשימות מספרים ואינדקס יחידני ומחזירה <span dir="ltr"><code>tuple</code></span> של אינדקס השורה ואינדקס העמודה.

השורות אינן חייבות להיות באותו אורך.

<div dir="ltr">

```python
get_index_from_single_value(numbers, 5)  # (1, 2)
```

</div>

### סעיף ב (20 נקודות)

רשימת רשימות מושלמת היא רשימה שבה מעבר על האיברים באמצעות פניות יחידניות מבקר בכל התאים ולבסוף מסתיים בתא שערכו 0.

<div dir="ltr">

```python
def is_perfect_lists(lists):
```

</div>

יש להתחיל בתא <span dir="ltr"><code>(0, 0)</code></span>.

ערכו מייצג את האינדקס היחידני של התא הבא שאליו עוברים.

ממשיכים כך עד שמגיעים לערך 0.

הפונקציה תחזיר <span dir="ltr"><code>True</code></span> אם ביקרנו בכל התאים והמעבר הסתיים ב־0, אחרת <span dir="ltr"><code>False</code></span>.

אין להיכנס למעגל אינסופי.

#### דוגמה לרשימה מושלמת

<div dir="ltr">

```python
numbers = [
    [3, 8, 9, 1, 6],
    [7, 0, 2, 5, 4]
]
```

</div>

סדר הביקור לפי אינדקס יחידני:

<div dir="ltr">

```text
0 -> 3 -> 1 -> 8 -> 5 -> 7 -> 2 -> 9 -> 4 -> 6
```

</div>

התא האחרון מכיל 0 וכל עשרת התאים נבדקו, לכן התוצאה <span dir="ltr"><code>True</code></span>.

#### דוגמה לרשימה שאינה מושלמת: סיום מוקדם

<div dir="ltr">

```python
numbers = [
    [2, 8, 3],
    [0, 5, 6, 9],
    [7, 4, 1]
]
```

</div>

סדר הביקור:

<div dir="ltr">

```text
0 -> 2 -> 3
```

</div>

מגיעים לתא שערכו 0 מבלי לעבור בכל האיברים, ולכן התוצאה <span dir="ltr"><code>False</code></span>.

#### דוגמה לרשימה שאינה מושלמת: מעגל

<div dir="ltr">

```python
numbers = [
    [2, 4, 3],
    [9, 5, 6, 8],
    [7, 1, 2]
]
```

</div>

סדר הביקור:

<div dir="ltr">

```text
0 -> 2 -> 3 -> 9 -> 2
```

</div>

התא באינדקס 2 כבר נבדק ולכן התוצאה <span dir="ltr"><code>False</code></span>.

אין לשנות את ערכי הרשימות.

חובה להשתמש בפונקציה מסעיף א, ואפשר להניח שהיא עובדת אם לא הצלחתם לממש אותה.

---

## שאלה 4: מבני נתונים (30 נקודות)

נתונים שני מאגרי נתונים:

<div dir="ltr">

```python
players = [
    dict(player_id=501, name="gogo", position="striker", goals=30),
    dict(player_id=502, name="momo", position="defender", goals=3),
    dict(player_id=503, name="yoyo", position=" striker ", goals=7),
    dict(player_id=504, name="dodo", position="defender", goals=5),
    dict(player_id=505, name="koko", position="midfielder", goals=15)
]

teams = [
    {"name": "Barcelona", "city": "Barcelona", "players": [505, 503]},
    {"name": "Liverpool", "city": "Liverpool", "players": [502, 504]},
    {"name": "Inter", "city": "Milan", "players": [501]}
]
```

</div>

### סעיף א (13 נקודות)

<div dir="ltr">

```python
def get_players_name_for_team(players, teams, team_name):
```

</div>

הפונקציה מקבלת רשימת שחקנים, רשימת קבוצות ושם קבוצה, ומחזירה את שמות השחקנים המשחקים בה.

סדר השמות חייב להיות לפי סדר מזהי השחקנים ברשימת הקבוצה.

<div dir="ltr">

```python
get_players_name_for_team(players, teams, "Liverpool")
# ["momo", "dodo"]
```

</div>

### סעיף ב (17 נקודות)

<div dir="ltr">

```python
def sign_player(players, teams, team_name, player_name):
```

</div>

הפונקציה מקבלת את רשימות השחקנים והקבוצות, שם קבוצה ושם שחקן, ומוסיפה את מזהה השחקן לסוף רשימת השחקנים של הקבוצה.

אם הקבוצה או השחקן אינם קיימים, או השחקן כבר משחק בקבוצה, יש להחזיר <span dir="ltr"><code>False</code></span>.

אחרת יש להחזיר <span dir="ltr"><code>True</code></span>.

אם השחקן משובץ בקבוצה אחרת יש להסירו ממנה, כך שלא יהיה משובץ בשתי קבוצות.

<div dir="ltr">

```python
sign_player(players, teams, "Inter", "momo")  # True

# teams לאחר השינוי:
[
    {"name": "Barcelona", "city": "Barcelona", "players": [505, 503]},
    {"name": "Liverpool", "city": "Liverpool", "players": [504]},
    {"name": "Inter", "city": "Milan", "players": [501, 502]}
]
```

</div>

---

[המבחן הקודם](exam_002.md) | [כל מבחני הדוגמה](README.md) | [המבחן הבא](exam_004.md) | [לפתרון המלא](solution_003.md) | [רמזים ודרכי פתרון](guide_003.md)

</div>
