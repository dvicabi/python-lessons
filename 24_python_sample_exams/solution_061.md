<div dir="rtl">

# פתרון מבחן דוגמה 061

[חזרה למבחן](exam_061.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה והשוואת רשימות מקוננות

### דרך הפתרון

בודקים תחילה ששתי הרשימות באותו אורך.

עבור כל זוג איברים בודקים את סוגיהם.

כאשר שניהם רשימות מפעילים את הפונקציה רקורסיבית, וכאשר שניהם מספרים משווים את הערכים בלבד.

### קוד הפתרון

<div dir="ltr">

```python
def nested_lists_are_equal(first, second):
    if len(first) != len(second):
        return False
    for a, b in zip(first, second):
        if isinstance(a, list) != isinstance(b, list):
            return False
        if isinstance(a, list):
            if not nested_lists_are_equal(a, b):
                return False
        elif a != b:
            return False
    return True
```

</div>

---

## שאלה 2: מחרוזות ובדיקת מרחק עריכה

### דרך הפתרון

אם הפרש האורכים גדול מאחד אין התאמה.

ברשימות באורך שווה מותר לכל היותר הבדל אחד.

באורכים שונים משתמשים בשני אינדקסים ומדלגים על תו אחד במחרוזת הארוכה כאשר נמצא הבדל.

### קוד הפתרון

<div dir="ltr">

```python
def at_most_one_edit(first, second):
    if abs(len(first) - len(second)) > 1:
        return False
    if len(first) == len(second):
        return sum(a != b for a, b in zip(first, second)) <= 1
    if len(first) > len(second):
        first, second = second, first
    i = j = 0
    skipped = False
    while i < len(first) and j < len(second):
        if first[i] == second[j]:
            i += 1
            j += 1
        else:
            if skipped:
                return False
            skipped = True
            j += 1
    return True
```

</div>

---

## שאלה 3: מטריצות ושיבוץ מקומות ישיבה

### דרך הפתרון

סופרים מקומות פנויים ברצף ומאפסים את המונה כאשר מגיעים למקום תפוס.

בסעיף ב סורקים שורות לפי סדרן, מעדכנים את המקומות רק לאחר מציאת רצף מתאים וממשיכים לקבוצה הבאה.

### קוד הפתרון

<div dir="ltr">

```python
def first_free_seat_block(row, group_size):
    count = 0
    for i in range(len(row)):
        if row[i] == 0:
            count += 1
            if count == group_size:
                return i - group_size + 1
        else:
            count = 0
    return -1


def seat_arriving_groups(hall, groups):
    result = []
    for size in groups:
        r = 0
        position = (-1, -1)
        while r < len(hall) and position[0] == -1:
            c = first_free_seat_block(hall[r], size)
            if c != -1:
                position = (r, c)
                for j in range(c, c + size):
                    hall[r][j] = 1
            r += 1
        result.append(position)
    return result
```

</div>

---

## שאלה 4: מבני נתונים וחישוב ציונים עם קנסות

### דרך הפתרון

שומרים לכל שאלה את התשובה התקינה האחרונה של התלמיד, כולל מחרוזת ריקה שמבטלת תשובה קודמת.

סורקים את השאלות ומחברים נקודות או מחסרים קנסות.

לאחר סיום החישוב מגבילים את הציון לאפס לפחות.

הדוח מחשב ציון לכל תלמיד ומרכז את העוברים והממוצע.

### קוד הפתרון

<div dir="ltr">

```python
def student_exam_result(questions, responses, student_id):
    last = {}
    for response in responses:
        if response["student_id"] == student_id and response["answer"] in ("A", "B", "C", "D", ""):
            last[response["question_id"]] = response["answer"]
    score = correct = wrong = blank = 0
    for question in questions:
        answer = last.get(question["id"], "")
        if answer == "":
            blank += 1
        elif answer == question["correct"]:
            correct += 1
            score += question["points"]
        else:
            wrong += 1
            score -= question["penalty"]
    return max(0, score), correct, wrong, blank


def exam_class_report(students, questions, responses, passing_score):
    grades = {}
    passed = []
    for student in students:
        grade, correct, wrong, blank = student_exam_result(questions, responses, student["id"])
        grades[student["id"]] = grade
        if grade >= passing_score:
            passed.append(student["name"])
    average = sum(grades.values()) / len(students) if students else 0
    return grades, passed, average
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן וכוללות בדיקת מצב הקלט כאשר נדרש עדכון במקום.

<div dir="ltr">

```python
def main():
    assert (nested_lists_are_equal([1, [2, 3], []], [1, [2, 3], []])) == (True)
    assert (nested_lists_are_equal([1, [2, 3]], [1, 2, 3])) == (False)
    assert (nested_lists_are_equal([[1], 2], [1, [2]])) == (False)
    assert (nested_lists_are_equal([[], [[]]], [[], [[]]])) == (True)
    assert (nested_lists_are_equal([1, [-2]], [1, [2]])) == (False)
    assert (nested_lists_are_equal([], [])) == (True)
    assert (nested_lists_are_equal([[]], [])) == (False)
    assert (at_most_one_edit("cat", "cut")) == (True)
    assert (at_most_one_edit("cat", "cats")) == (True)
    assert (at_most_one_edit("cat", "at")) == (True)
    assert (at_most_one_edit("same", "same")) == (True)
    assert (at_most_one_edit("ab", "ba")) == (False)
    assert (at_most_one_edit("abc", "axcd")) == (False)
    assert (at_most_one_edit("abc", "a")) == (False)
    assert (at_most_one_edit("", "a")) == (True)
    assert (at_most_one_edit("", "")) == (True)
    assert (at_most_one_edit("A B", "AB")) == (True)
    hall = [[1, 0, 0, 1, 0, 0, 0], [0, 0, 1, 0, 0, 0, 1], [0, 0, 0, 0, 1, 0, 0]]
    assert (first_free_seat_block([1, 0, 0, 1, 0, 0, 0], 2)) == (1)
    assert (first_free_seat_block([1, 0, 0, 1, 0, 0, 0], 3)) == (4)
    assert (first_free_seat_block([1, 0, 0, 1, 0, 0, 0], 4)) == (-1)
    assert (first_free_seat_block([0, 0, 1, 0, 0, 0, 1], 2)) == (0)
    assert (first_free_seat_block([0, 0, 0], 3)) == (0)
    assert (first_free_seat_block([1, 1], 1)) == (-1)
    assert (first_free_seat_block([], 1)) == (-1)
    hall = [[1, 0, 0, 1, 0, 0, 0], [0, 0, 1, 0, 0, 0, 1], [0, 0, 0, 0, 1, 0, 0]]
    assert (seat_arriving_groups(hall, [3, 2, 4, 2, 1])) == ([(0, 4), (0, 1), (2, 0), (1, 0), (1, 3)])
    assert (hall) == ([[1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 0, 0, 1], [1, 1, 1, 1, 1, 0, 0]])
    hall = [[0, 0], [0, 0]]
    assert (seat_arriving_groups(hall, [2, 3, 1, 1])) == ([(0, 0), (-1, -1), (1, 0), (1, 1)])
    assert (hall) == ([[1, 1], [1, 1]])
    hall = []
    assert (seat_arriving_groups(hall, [1, 2])) == ([(-1, -1), (-1, -1)])
    assert (hall) == ([])
    hall = [[1, 0, 0, 1, 0, 0, 0], [0, 0, 1, 0, 0, 0, 1], [0, 0, 0, 0, 1, 0, 0]]
    assert (seat_arriving_groups(hall, [])) == ([])
    assert (hall) == ([[1, 0, 0, 1, 0, 0, 0], [0, 0, 1, 0, 0, 0, 1], [0, 0, 0, 0, 1, 0, 0]])
    students = [ {"id": 11, "name": "Dana"}, {"id": 12, "name": "Avi"}, {"id": 13, "name": "Noa"}, {"id": 14, "name": "Eli"} ]
    questions = [ {"id": 1, "correct": "B", "points": 10, "penalty": 2}, {"id": 2, "correct": "A", "points": 15, "penalty": 3}, {"id": 3, "correct": "D", "points": 20, "penalty": 5}, {"id": 4, "correct": "C", "points": 5, "penalty": 1} ]
    responses = [ {"student_id": 11, "question_id": 1, "answer": "A"}, {"student_id": 11, "question_id": 1, "answer": "B"}, {"student_id": 11, "question_id": 2, "answer": "A"}, {"student_id": 11, "question_id": 3, "answer": ""}, {"student_id": 11, "question_id": 4, "answer": "A"}, {"student_id": 12, "question_id": 1, "answer": "D"}, {"student_id": 12, "question_id": 2, "answer": "A"}, {"student_id": 12, "question_id": 3, "answer": "D"}, {"student_id": 12, "question_id": 3, "answer": "X"}, {"student_id": 13, "question_id": 1, "answer": "A"}, {"student_id": 13, "question_id": 2, "answer": "B"} ]
    assert (student_exam_result(questions, responses, 11)) == ((24, 2, 1, 1))
    assert (student_exam_result(questions, responses, 12)) == ((33, 2, 1, 1))
    assert (student_exam_result(questions, responses, 13)) == ((0, 0, 2, 2))
    assert (student_exam_result(questions, responses, 14)) == ((0, 0, 0, 4))
    assert (student_exam_result(questions, responses, 999)) == ((0, 0, 0, 4))
    assert (student_exam_result([], [], 11)) == ((0, 0, 0, 0))
    assert (exam_class_report(students, questions, responses, 25)) == (({11: 24, 12: 33, 13: 0, 14: 0}, ["Avi"], 14.25))
    assert (exam_class_report(students, questions, responses, 20)) == (({11: 24, 12: 33, 13: 0, 14: 0}, ["Dana", "Avi"], 14.25))
    assert (exam_class_report(students, questions, responses, 0)) == (({11: 24, 12: 33, 13: 0, 14: 0}, ["Dana", "Avi", "Noa", "Eli"], 14.25))
    assert (exam_class_report(students, questions, responses, 50)) == (({11: 24, 12: 33, 13: 0, 14: 0}, [], 14.25))
    assert (exam_class_report(students, questions, [], 10)) == (({11: 0, 12: 0, 13: 0, 14: 0}, [], 0))
    assert (exam_class_report([], questions, responses, 20)) == (({}, [], 0))
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_061.md) | [כל המבחנים](README.md)

</div>
