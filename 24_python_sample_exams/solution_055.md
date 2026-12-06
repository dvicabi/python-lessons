<div dir="rtl">

# פתרון מבחן דוגמה 055

[חזרה למבחן](exam_055.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה ובחירת איברים לא סמוכים

### דרך הפתרון

בכל מיקום משווים בין בחירת האיבר ודילוג על שכנו לבין דילוג על האיבר עצמו.

תנאי העצירה מחזיר אפס, ולכן בחירה ריקה עדיפה כאשר כל הערכים שליליים.

### קוד הפתרון

<div dir="ltr">

```python
def max_nonadjacent_sum(numbers):
    def best(i):
        if i >= len(numbers):
            return 0
        return max(numbers[i] + best(i + 2), best(i + 1))
    return best(0)
```

</div>

---

## שאלה 2: מחרוזות וקיצור מילים ארוכות

### דרך הפתרון

קוראים כל רצף של אותיות באנגלית.

אם אורכו מגיע לסף, משאירים את שני הקצוות ומוסיפים את מספר האותיות הפנימיות.

יתר התווים מועתקים ללא שינוי.

### קוד הפתרון

<div dir="ltr">

```python
def abbreviate_long_words(text, minimum_length):
    result = []
    i = 0
    while i < len(text):
        if "a" <= text[i] <= "z" or "A" <= text[i] <= "Z":
            j = i + 1
            while j < len(text) and ("a" <= text[j] <= "z" or "A" <= text[j] <= "Z"):
                j += 1
            word = text[i:j]
            if len(word) >= minimum_length:
                result.append(word[0] + str(len(word) - 2) + word[-1])
            else:
                result.append(word)
            i = j
        else:
            result.append(text[i])
            i += 1
    return "".join(result)
```

</div>

---

## שאלה 3: רשימות ומטריצות וסימולציית מיזוג אריחים

### דרך הפתרון

מסירים זמנית את האפסים ומשתמשים באינדקס כדי למזג זוגות זהים ללא מיזוג חוזר.

לאחר מכן משלימים אפסים עד לאורך המקורי.

בסעיף ב מפעילים את אותה פעולה על כל שורה וסופרים את השורות שהשתנו.

### קוד הפתרון

<div dir="ltr">

```python
def slide_and_merge_row(row):
    tiles = [value for value in row if value != 0]
    result = []
    score = 0
    i = 0
    while i < len(tiles):
        if i + 1 < len(tiles) and tiles[i] == tiles[i + 1]:
            value = tiles[i] * 2
            result.append(value)
            score += value
            i += 2
        else:
            result.append(tiles[i])
            i += 1
    result.extend([0] * (len(row) - len(result)))
    return result, score


def slide_board_left(board):
    result = []
    score = changed = 0
    for row in board:
        new_row, points = slide_and_merge_row(row)
        result.append(new_row)
        score += points
        changed += int(new_row != row)
    return result, score, changed
```

</div>

---

## שאלה 4: מבני נתונים וחלוקת חשבון משותף

### דרך הפתרון

מסירים כפילויות של סועדים בכל פריט ומחלקים את מחירו במספר המשתתפים השונים.

בסעיף השני מחשבים לכל סועד את חלקו ואת התוספת, ללא עיגול.

### קוד הפתרון

<div dir="ltr">

```python
def diner_subtotal(diners, items, diner_id):
    if not any(d["id"] == diner_id for d in diners):
        return None
    total = 0
    for item in items:
        ids = set(item["diners"])
        if diner_id in ids:
            total += item["price"] / len(ids)
    return total


def split_shared_bill(diners, items, service_percent):
    bills = {}
    for diner in diners:
        subtotal = diner_subtotal(diners, items, diner["id"])
        bills[diner["name"]] = subtotal * (100 + service_percent) / 100
    return bills, sum(bills.values())
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן וכוללות בדיקת מצב הקלט כאשר נדרש עדכון במקום.

<div dir="ltr">

```python
def main():
    assert (max_nonadjacent_sum([2, 7, 9, 3, 1])) == (12)
    assert (max_nonadjacent_sum([5, 1, 1, 5])) == (10)
    assert (max_nonadjacent_sum([4, 10, 4])) == (10)
    assert (max_nonadjacent_sum([-2, -7, -1])) == (0)
    assert (max_nonadjacent_sum([0, 0, 0])) == (0)
    assert (max_nonadjacent_sum([6])) == (6)
    assert (max_nonadjacent_sum([-3])) == (0)
    assert (max_nonadjacent_sum([])) == (0)
    assert (abbreviate_long_words("internationalization and localization", 5)) == ("i18n and l10n")
    assert (abbreviate_long_words("Hello, WORLD!", 5)) == ("H3o, W3D!")
    assert (abbreviate_long_words("abc ab a", 3)) == ("a1c ab a")
    assert (abbreviate_long_words("version123Update", 4)) == ("v5n123U4e")
    assert (abbreviate_long_words("  code   programming  ", 5)) == ("  code   p9g  ")
    assert (abbreviate_long_words("", 3)) == ("")
    assert (slide_and_merge_row([2, 0, 2, 4])) == (([4, 4, 0, 0], 4))
    assert (slide_and_merge_row([2, 2, 2, 2])) == (([4, 4, 0, 0], 8))
    assert (slide_and_merge_row([4, 4, 8, 0])) == (([8, 8, 0, 0], 8))
    assert (slide_and_merge_row([0, 2, 2, 2])) == (([4, 2, 0, 0], 4))
    assert (slide_and_merge_row([2, 4, 8])) == (([2, 4, 8], 0))
    assert (slide_and_merge_row([0, 0])) == (([0, 0], 0))
    assert (slide_and_merge_row([])) == (([], 0))
    assert (slide_board_left([[2, 0, 2, 4], [2, 2, 2, 2], [0, 0, 4, 4]])) == (([[4, 4, 0, 0], [4, 4, 0, 0], [8, 0, 0, 0]], 20, 3))
    assert (slide_board_left([[2, 4, 0], [8, 0, 0]])) == (([[2, 4, 0], [8, 0, 0]], 0, 0))
    assert (slide_board_left([[0, 0], [0, 0]])) == (([[0, 0], [0, 0]], 0, 0))
    assert (slide_board_left([[], []])) == (([[], []], 0, 0))
    assert (slide_board_left([])) == (([], 0, 0))
    diners = [ {"id": 1, "name": "Dana"}, {"id": 2, "name": "Avi"}, {"id": 3, "name": "Noa"}, {"id": 4, "name": "Eli"} ]
    items = [ {"id": 11, "price": 60, "diners": [1, 2, 3]}, {"id": 12, "price": 30, "diners": [1, 3]}, {"id": 13, "price": 24, "diners": [2]}, {"id": 14, "price": 40, "diners": [1, 2]}, {"id": 15, "price": 20, "diners": [3, 3, 2]} ]
    assert (diner_subtotal(diners, items, 1)) == (55)
    assert (diner_subtotal(diners, items, 2)) == (74)
    assert (diner_subtotal(diners, items, 3)) == (45)
    assert (diner_subtotal(diners, items, 4)) == (0)
    assert (diner_subtotal(diners, items, 9)) == (None)
    assert (diner_subtotal(diners, [], 1)) == (0)
    assert (split_shared_bill(diners, items, 0)) == (({"Dana": 55, "Avi": 74, "Noa": 45, "Eli": 0}, 174))
    assert (split_shared_bill(diners, items, 10)) == (({"Dana": 60.5, "Avi": 81.4, "Noa": 49.5, "Eli": 0}, 191.4))
    assert (split_shared_bill(diners, items, 20)) == (({"Dana": 66, "Avi": 88.8, "Noa": 54, "Eli": 0}, 208.8))
    assert (split_shared_bill(diners, [], 10)) == (({"Dana": 0, "Avi": 0, "Noa": 0, "Eli": 0}, 0))
    assert (split_shared_bill([], [], 0)) == (({}, 0))
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_055.md) | [כל המבחנים](README.md)

</div>
