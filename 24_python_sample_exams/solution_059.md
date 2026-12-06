<div dir="rtl">

# פתרון מבחן דוגמה 059

[חזרה למבחן](exam_059.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה וחישוב עליות מצטברות

### דרך הפתרון

בכל קריאה משווים את הגובה הנוכחי לגובה הקודם.

מוסיפים רק הפרש חיובי ומעבירים את הגובה הנוכחי לקריאה הבאה.

מתחילים בגובה אפס.

### קוד הפתרון

<div dir="ltr">

```python
def total_ascent(numbers):
    def scan(i, previous):
        if i == len(numbers):
            return 0
        return max(0, numbers[i] - previous) + scan(i + 1, numbers[i])
    return scan(0, 0)
```

</div>

---

## שאלה 2: מחרוזות והזזה מעגלית של מזהה

### דרך הפתרון

מפרידים את המזהה מהמספר ובודקים שכל חלק עומד בתנאים.

מחשבים את ההזזה באמצעות שארית חלוקה באורך המילה, כך שגם הזזה גדולה או שלילית מתבצעת ללא סיבובים מיותרים.

### קוד הפתרון

<div dir="ltr">

```python
def decode_identifier_shift(text):
    parts = text.split(":")
    if len(parts) != 2:
        return None
    word, value = parts
    if not word or any(not ("a" <= c <= "z" or "A" <= c <= "Z") for c in word):
        return None
    negative = value.startswith("-")
    digits = value[1:] if value.startswith(("+", "-")) else value
    if not digits or any(c not in "0123456789" for c in digits):
        return None
    shift = 0
    for digit in digits:
        shift = (shift * 10 + int(digit)) % len(word)
    if negative:
        shift = -shift % len(word)
    return word[shift:] + word[:shift]
```

</div>

---

## שאלה 3: מטריצות ושחלוף במקום

### דרך הפתרון

מחליפים כל תא עם התא שמיקומו מתקבל מהחלפת השורה והעמודה.

בודקים אם הערכים שונים לפני השינוי.

בסעיף ב סורקים רק את התאים מעל האלכסון הראשי כדי שכל זוג יוחלף פעם אחת.

### קוד הפתרון

<div dir="ltr">

```python
def transpose_pair(matrix, row, col):
    changed = matrix[row][col] != matrix[col][row]
    matrix[row][col], matrix[col][row] = matrix[col][row], matrix[row][col]
    return changed


def transpose_square_in_place(matrix):
    count = 0
    for r in range(len(matrix)):
        for c in range(r + 1, len(matrix)):
            if transpose_pair(matrix, r, c):
                count += 1
    return count
```

</div>

---

## שאלה 4: מבני נתונים ובדיקת השלמת הדרכות

### דרך הפתרון

אוספים לקבוצה את מזהי המפגשים שבהם נכח המשתתף.

סורקים את מפגשי החובה לפי סדרם ומחזירים את החסרים.

בדוח מקבצים משתתפים לפי קבוצות ומבחינים בין משלימים למשתתפים שחסרים להם מפגשים.

### קוד הפתרון

<div dir="ltr">

```python
def missing_required_sessions(sessions, attendance, person_id):
    attended = {record["session_id"] for record in attendance if record["person_id"] == person_id}
    return [session["id"] for session in sessions
            if session["required"] and session["id"] not in attended]


def group_training_completion(participants, sessions, attendance):
    result = {}
    for participant in participants:
        group = result.setdefault(participant["group"], {"complete": 0, "incomplete": []})
        missing = missing_required_sessions(sessions, attendance, participant["id"])
        if missing:
            group["incomplete"].append(participant["name"])
        else:
            group["complete"] += 1
    return result
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן וכוללות בדיקת מצב הקלט כאשר נדרש עדכון במקום.

<div dir="ltr">

```python
def main():
    assert (total_ascent([3, 5, 2, 6])) == (9)
    assert (total_ascent([0, 4, 4, 1, 3])) == (6)
    assert (total_ascent([5, 4, 3])) == (5)
    assert (total_ascent([0, 0])) == (0)
    assert (total_ascent([7])) == (7)
    assert (total_ascent([])) == (0)
    assert (decode_identifier_shift("abcde:2")) == ("cdeab")
    assert (decode_identifier_shift("abcde:-2")) == ("deabc")
    assert (decode_identifier_shift("aBcD:+5")) == ("BcDa")
    assert (decode_identifier_shift("XYZ:0")) == ("XYZ")
    assert (decode_identifier_shift("A:100")) == ("A")
    assert (decode_identifier_shift("ab:-")) == (None)
    assert (decode_identifier_shift("abc:2:3")) == (None)
    assert (decode_identifier_shift("a1:2")) == (None)
    assert (decode_identifier_shift("")) == (None)
    matrix = [[2, 5, 3, 9], [1, 4, 8, 7], [2, 6, 1, 5], [9, 3, 4, 2]]
    matrix = [[1, 7], [3, 4]]
    assert (transpose_pair(matrix, 0, 1)) == (True)
    assert (matrix) == ([[1, 3], [7, 4]])
    assert (transpose_pair(matrix, 0, 0)) == (False)
    assert (matrix) == ([[1, 3], [7, 4]])
    matrix = [[2, 5], [5, 8]]
    assert (transpose_pair(matrix, 1, 0)) == (False)
    matrix = [[2, 5, 3, 9], [1, 4, 8, 7], [2, 6, 1, 5], [9, 3, 4, 2]]
    assert (transpose_square_in_place(matrix)) == (5)
    assert (matrix) == ([[2, 1, 2, 9], [5, 4, 6, 3], [3, 8, 1, 4], [9, 7, 5, 2]])
    matrix = [[1, 2], [2, 1]]
    assert (transpose_square_in_place(matrix)) == (0)
    assert (matrix) == ([[1, 2], [2, 1]])
    matrix = [[1, 3], [4, 2]]
    assert (transpose_square_in_place(matrix)) == (1)
    assert (matrix) == ([[1, 4], [3, 2]])
    matrix = [[7]]
    assert (transpose_square_in_place(matrix)) == (0)
    assert (matrix) == ([[7]])
    matrix = []
    assert (transpose_square_in_place(matrix)) == (0)
    assert (matrix) == ([])
    participants = [ {"id": 1, "name": "Dana", "group": "A"}, {"id": 2, "name": "Avi", "group": "A"}, {"id": 3, "name": "Noa", "group": "B"}, {"id": 4, "name": "Eli", "group": "C"} ]
    sessions = [ {"id": 11, "required": True}, {"id": 12, "required": False}, {"id": 13, "required": True}, {"id": 14, "required": True} ]
    attendance = [ {"person_id": 1, "session_id": 11}, {"person_id": 1, "session_id": 13}, {"person_id": 1, "session_id": 13}, {"person_id": 2, "session_id": 11}, {"person_id": 2, "session_id": 12}, {"person_id": 3, "session_id": 11}, {"person_id": 3, "session_id": 13}, {"person_id": 3, "session_id": 14} ]
    assert (missing_required_sessions(sessions, attendance, 1)) == ([14])
    assert (missing_required_sessions(sessions, attendance, 2)) == ([13, 14])
    assert (missing_required_sessions(sessions, attendance, 3)) == ([])
    assert (missing_required_sessions(sessions, attendance, 4)) == ([11, 13, 14])
    assert (missing_required_sessions(sessions, attendance, 9)) == ([11, 13, 14])
    assert (group_training_completion(participants, sessions, attendance)) == ({"A": {"complete": 0, "incomplete": ["Dana", "Avi"]}, "B": {"complete": 1, "incomplete": []}, "C": {"complete": 0, "incomplete": ["Eli"]}})
    assert (group_training_completion(participants, [], [])) == ({"A": {"complete": 2, "incomplete": []}, "B": {"complete": 1, "incomplete": []}, "C": {"complete": 1, "incomplete": []}})
    assert (group_training_completion(participants, sessions, [])) == ({"A": {"complete": 0, "incomplete": ["Dana", "Avi"]}, "B": {"complete": 0, "incomplete": ["Noa"]}, "C": {"complete": 0, "incomplete": ["Eli"]}})
    assert (group_training_completion([], sessions, attendance)) == ({})
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_059.md) | [כל המבחנים](README.md)

</div>
