<div dir="rtl">

# פתרון מבחן דוגמה 032

[חזרה למבחן](exam_032.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

בכל קריאה בודקים את ספרת היחידות.

ספרה שאינה אפס מוכפלת בתוצאת הקריאה הבאה, ואפס אינו משפיע על המכפלה.

תנאי העצירה מחזיר 1, האיבר הנייטרלי בכפל.

### קוד הפתרון

<div dir="ltr">

```python
def nonzero_digit_product(num):
    if num == 0:
        return 1
    digit = num % 10
    return (digit if digit != 0 else 1) * nonzero_digit_product(num // 10)
```

</div>

---

## שאלה 2: מחרוזות והשוואת חתימות מילים

### דרך הפתרון

חתימת מילה היא רשימת האותיות שלה לאחר המרה לקטנות ומיון.

מזהים מילים המורכבות מאותיות באנגלית ומשווים את החתימה לחתימת היעד, תוך שמירה על המילה המקורית.

### קוד הפתרון

<div dir="ltr">

```python
def matching_word_signatures(text, target):
    signature = sorted(target.lower())
    result = []
    word = ""
    for char in text + " ":
        if "a" <= char <= "z" or "A" <= char <= "Z":
            word += char
        elif word:
            if sorted(word.lower()) == signature:
                result.append(word)
            word = ""
    return result
```

</div>

---

## שאלה 3: מטריצות והצלבת שורות ועמודות

### דרך הפתרון

סוכמים את השורה ואת העמודה ומחסרים את התא המשותף כדי שלא ייספר פעמיים.

סורקים את כל התאים ושומרים את הסכום המזערי ואת כל מיקומי התאים בעלי אותו סכום.

### קוד הפתרון

<div dir="ltr">

```python
def row_column_cross_sum(matrix, row, col):
    return sum(matrix[row]) + sum(line[col] for line in matrix) - matrix[row][col]


def minimum_cross_positions(matrix):
    best = None
    positions = []
    for r in range(len(matrix)):
        for c in range(len(matrix[r])):
            total = row_column_cross_sum(matrix, r, c)
            if best is None or total < best:
                best = total
                positions = [(r, c)]
            elif total == best:
                positions.append((r, c))
    return positions, best
```

</div>

---

## שאלה 4: מבני נתונים וניהול מנויים

### דרך הפתרון

מחלצים את השנה והחודש ממספר התאריך באמצעות חלוקה שלמה ב־100.

סוכמים את הכניסות של המנוי בחודש ומחייבים רק כניסות מעבר למכסה.

בדוח מרכזים את החיובים ואת שמות החייבים.

### קוד הפתרון

<div dir="ltr">

```python
def member_monthly_charge(members, visits, member_id, month):
    member = next((m for m in members if m["id"] == member_id), None)
    if member is None:
        return -1, -1
    entries = sum(v["entries"] for v in visits
                  if v["member_id"] == member_id and v["date"] // 100 == month)
    charge = max(0, entries - member["included"]) * member["extra_price"]
    return entries, charge


def club_monthly_report(members, visits, month):
    charges = {}
    charged = []
    for member in members:
        entries, charge = member_monthly_charge(members, visits, member["id"], month)
        charges[member["id"]] = charge
        if charge > 0:
            charged.append(member["name"])
    return charges, sum(charges.values()), charged
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן.

<div dir="ltr">

```python
def main():
    assert (nonzero_digit_product(20304)) == (24), "nonzero_digit_product example 1"
    assert (nonzero_digit_product(105)) == (5), "nonzero_digit_product example 2"
    assert (nonzero_digit_product(1111)) == (1), "nonzero_digit_product example 3"
    assert (nonzero_digit_product(987)) == (504), "nonzero_digit_product example 4"
    assert (nonzero_digit_product(0)) == (1), "nonzero_digit_product example 5"
    assert (matching_word_signatures("Listen silent! enlist, stone LISTEN", "silent")) == (["Listen", "silent", "enlist", "LISTEN"]), "matching_word_signatures example 6"
    assert (matching_word_signatures("aab ABA abb ba", "AAB")) == (["aab", "ABA"]), "matching_word_signatures example 7"
    assert (matching_word_signatures("cat2act_tac", "cat")) == (["cat", "act", "tac"]), "matching_word_signatures example 8"
    assert (matching_word_signatures("ab abc aabb", "abb")) == ([]), "matching_word_signatures example 9"
    assert (matching_word_signatures("", "abc")) == ([]), "matching_word_signatures example 10"
    matrix = [ [3, 1, 4], [2, 8, 0], [5, 2, 1] ]
    assert (row_column_cross_sum(matrix, 0, 0)) == (15), "row_column_cross_sum example 11"
    assert (row_column_cross_sum(matrix, 1, 1)) == (13), "row_column_cross_sum example 12"
    assert (row_column_cross_sum(matrix, 2, 2)) == (12), "row_column_cross_sum example 13"
    assert (row_column_cross_sum([[7]], 0, 0)) == (7), "row_column_cross_sum example 14"
    assert (minimum_cross_positions(matrix)) == (([(0, 2)], 9)), "minimum_cross_positions example 15"
    assert (minimum_cross_positions([[1, 1], [1, 1]])) == (([(0, 0), (0, 1), (1, 0), (1, 1)], 3)), "minimum_cross_positions example 16"
    assert (minimum_cross_positions([[-2, -5], [3, 0]])) == (([(0, 1)], -7)), "minimum_cross_positions example 17"
    assert (minimum_cross_positions([[], []])) == (([], None)), "minimum_cross_positions example 18"
    assert (minimum_cross_positions([])) == (([], None)), "minimum_cross_positions example 19"
    members = [ {"id": 1, "name": "Dana", "included": 4, "extra_price": 20}, {"id": 2, "name": "Avi", "included": 2, "extra_price": 30}, {"id": 3, "name": "Noa", "included": 5, "extra_price": 15} ]
    visits = [ {"member_id": 1, "date": 20261102, "entries": 2}, {"member_id": 1, "date": 20261115, "entries": 4}, {"member_id": 2, "date": 20261110, "entries": 2}, {"member_id": 2, "date": 20261201, "entries": 3}, {"member_id": 1, "date": 20261202, "entries": 1} ]
    assert (member_monthly_charge(members, visits, 1, 202611)) == ((6, 40)), "member_monthly_charge example 20"
    assert (member_monthly_charge(members, visits, 2, 202611)) == ((2, 0)), "member_monthly_charge example 21"
    assert (member_monthly_charge(members, visits, 2, 202612)) == ((3, 30)), "member_monthly_charge example 22"
    assert (member_monthly_charge(members, visits, 3, 202611)) == ((0, 0)), "member_monthly_charge example 23"
    assert (member_monthly_charge(members, visits, 9, 202611)) == ((-1, -1)), "member_monthly_charge example 24"
    assert (club_monthly_report(members, visits, 202611)) == (({1: 40, 2: 0, 3: 0}, 40, ["Dana"])), "club_monthly_report example 25"
    assert (club_monthly_report(members, visits, 202612)) == (({1: 0, 2: 30, 3: 0}, 30, ["Avi"])), "club_monthly_report example 26"
    assert (club_monthly_report(members, [], 202611)) == (({1: 0, 2: 0, 3: 0}, 0, [])), "club_monthly_report example 27"
    assert (club_monthly_report([], [], 202611)) == (({}, 0, [])), "club_monthly_report example 28"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_032.md) | [כל המבחנים](README.md)

</div>
