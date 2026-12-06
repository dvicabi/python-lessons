<div dir="rtl">

# פתרון מבחן דוגמה 051

[חזרה למבחן](exam_051.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה וחישוב פולינום

### דרך הפתרון

מחשבים פולינום באמצעות צבירה רקורסיבית.

בכל קריאה מכפילים את הערך המצטבר במשתנה ומוסיפים את המקדם הנוכחי.

כך אין צורך לחשב חזקות.

### קוד הפתרון

<div dir="ltr">

```python
def evaluate_polynomial(coefficients, x):
    def scan(i, value):
        if i == len(coefficients):
            return value
        return scan(i + 1, value * x + coefficients[i])
    return scan(0, 0)
```

</div>

---

## שאלה 2: מחרוזות ופענוח מספרים רומיים

### דרך הפתרון

לכל אות מוצאים את הערך באמצעות מילון.

אם ערך האות הבאה גדול ממנו מחסרים את הערך הנוכחי, ובכל מקרה אחר מוסיפים אותו.

### קוד הפתרון

<div dir="ltr">

```python
def roman_to_integer(text):
    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    for i in range(len(text)):
        value = values[text[i]]
        if i + 1 < len(text) and value < values[text[i + 1]]:
            total -= value
        else:
            total += value
    return total
```

</div>

---

## שאלה 3: מטריצות וחיפוש במידע ממוין

### דרך הפתרון

מתחילים בפינה הימנית העליונה.

אם הערך גדול מהיעד מתקדמים שמאלה, ואם הוא קטן מהיעד מתקדמים למטה.

שומרים במילון תוצאות של יעדים שכבר חיפשנו כדי שכל יעד שונה ייבדק לכל היותר פעם אחת.

### קוד הפתרון

<div dir="ltr">

```python
def search_sorted_matrix(matrix, target):
    if not matrix or not matrix[0]:
        return -1, -1
    row, col = 0, len(matrix[0]) - 1
    while row < len(matrix) and col >= 0:
        value = matrix[row][col]
        if value == target:
            return row, col
        if value > target:
            col -= 1
        else:
            row += 1
    return -1, -1


def locate_requested_values(matrix, targets):
    cache = {}
    found = []
    missing = []
    for target in targets:
        if target not in cache:
            cache[target] = search_sorted_matrix(matrix, target)
        r, c = cache[target]
        if r == -1:
            missing.append(target)
        else:
            found.append((target, r, c))
    return found, missing
```

</div>

---

## שאלה 4: מבני נתונים והתאמת שפות

### דרך הפתרון

עוברים על השפות לפי סדר העדיפות ומחזירים את התרגום הראשון שנמצא להודעה.

בדוח סורקים את כל ההודעות, שומרים את התרגום או את שם ההודעה החסרה ומונים את השפות שנבחרו.

### קוד הפתרון

<div dir="ltr">

```python
def preferred_translation(messages, translations, message_id, languages):
    if not any(m["id"] == message_id for m in messages):
        return None
    for language in languages:
        for translation in translations:
            if translation["message_id"] == message_id and translation["language"] == language:
                return language, translation["text"]
    return None


def translation_coverage_report(messages, translations, languages):
    translated = {}
    missing = []
    counts = {}
    for message in messages:
        result = preferred_translation(messages, translations, message["id"], languages)
        if result is None:
            missing.append(message["title"])
        else:
            language, text = result
            translated[message["title"]] = text
            counts[language] = counts.get(language, 0) + 1
    return translated, missing, counts
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן וכוללות בדיקת מצב הקלט כאשר נדרש עדכון במקום.

<div dir="ltr">

```python
def main():
    assert (evaluate_polynomial([2, -3, 4], 2)) == (6), "evaluate_polynomial example 1"
    assert (evaluate_polynomial([1, 0, -1], 3)) == (8), "evaluate_polynomial example 2"
    assert (evaluate_polynomial([4, -2], -2)) == (-10), "evaluate_polynomial example 3"
    assert (evaluate_polynomial([0, 5, 3], 0)) == (3), "evaluate_polynomial example 4"
    assert (evaluate_polynomial([7], -4)) == (7), "evaluate_polynomial example 5"
    assert (evaluate_polynomial([], 9)) == (0), "evaluate_polynomial example 6"
    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    assert (roman_to_integer("III")) == (3), "roman_to_integer example 7"
    assert (roman_to_integer("IV")) == (4), "roman_to_integer example 8"
    assert (roman_to_integer("IX")) == (9), "roman_to_integer example 9"
    assert (roman_to_integer("XLII")) == (42), "roman_to_integer example 10"
    assert (roman_to_integer("MCMXCIV")) == (1994), "roman_to_integer example 11"
    assert (roman_to_integer("MMXXVI")) == (2026), "roman_to_integer example 12"
    assert (roman_to_integer("")) == (0), "roman_to_integer example 13"
    matrix = [[1, 4, 7, 11], [3, 5, 9, 13], [6, 8, 12, 15]]
    assert (search_sorted_matrix(matrix, 1)) == ((0, 0)), "search_sorted_matrix example 14"
    assert (search_sorted_matrix(matrix, 9)) == ((1, 2)), "search_sorted_matrix example 15"
    assert (search_sorted_matrix(matrix, 15)) == ((2, 3)), "search_sorted_matrix example 16"
    assert (search_sorted_matrix(matrix, 10)) == ((-1, -1)), "search_sorted_matrix example 17"
    assert (search_sorted_matrix(matrix, -1)) == ((-1, -1)), "search_sorted_matrix example 18"
    assert (search_sorted_matrix(matrix, 6)) == ((2, 0)), "search_sorted_matrix example 19"
    assert (search_sorted_matrix([], 7)) == ((-1, -1)), "search_sorted_matrix example 20"
    assert (locate_requested_values(matrix, [9, 4, 10, 9, 15])) == (([(9, 1, 2), (4, 0, 1), (9, 1, 2), (15, 2, 3)], [10])), "locate_requested_values example 21"
    assert (locate_requested_values(matrix, [-1, 2])) == (([], [-1, 2])), "locate_requested_values example 22"
    assert (locate_requested_values(matrix, [11, 1, 8])) == (([(11, 0, 3), (1, 0, 0), (8, 2, 1)], [])), "locate_requested_values example 23"
    assert (locate_requested_values(matrix, [])) == (([], [])), "locate_requested_values example 24"
    assert (locate_requested_values([], [2, 2, 5])) == (([], [2, 2, 5])), "locate_requested_values example 25"
    messages = [ {"id": 1, "title": "Welcome"}, {"id": 2, "title": "Help"}, {"id": 3, "title": "Settings"}, {"id": 4, "title": "Exit"} ]
    translations = [ {"message_id": 1, "language": "he", "text": "Welcome HE"}, {"message_id": 1, "language": "en", "text": "Welcome EN"}, {"message_id": 2, "language": "en", "text": "Help EN"}, {"message_id": 2, "language": "fr", "text": "Help FR"}, {"message_id": 3, "language": "fr", "text": "Settings FR"} ]
    assert (preferred_translation(messages, translations, 1, ["he", "en"])) == (("he", "Welcome HE")), "preferred_translation example 26"
    assert (preferred_translation(messages, translations, 2, ["he", "en"])) == (("en", "Help EN")), "preferred_translation example 27"
    assert (preferred_translation(messages, translations, 2, ["fr", "en"])) == (("fr", "Help FR")), "preferred_translation example 28"
    assert (preferred_translation(messages, translations, 3, ["he", "en"])) == (None), "preferred_translation example 29"
    assert (preferred_translation(messages, translations, 9, ["en"])) == (None), "preferred_translation example 30"
    assert (preferred_translation(messages, translations, 1, [])) == (None), "preferred_translation example 31"
    assert (translation_coverage_report(messages, translations, ["he", "en", "fr"])) == (({"Welcome": "Welcome HE", "Help": "Help EN", "Settings": "Settings FR"}, ["Exit"], {"he": 1, "en": 1, "fr": 1})), "translation_coverage_report example 32"
    assert (translation_coverage_report(messages, translations, ["fr", "en"])) == (({"Welcome": "Welcome EN", "Help": "Help FR", "Settings": "Settings FR"}, ["Exit"], {"en": 1, "fr": 2})), "translation_coverage_report example 33"
    assert (translation_coverage_report(messages, translations, ["en"])) == (({"Welcome": "Welcome EN", "Help": "Help EN"}, ["Settings", "Exit"], {"en": 2})), "translation_coverage_report example 34"
    assert (translation_coverage_report(messages, translations, [])) == (({}, ["Welcome", "Help", "Settings", "Exit"], {})), "translation_coverage_report example 35"
    assert (translation_coverage_report([], [], ["en"])) == (({}, [], {})), "translation_coverage_report example 36"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_051.md) | [כל המבחנים](README.md)

</div>
