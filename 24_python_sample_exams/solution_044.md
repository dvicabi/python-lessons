<div dir="rtl">

# פתרון מבחן דוגמה 044

[חזרה למבחן](exam_044.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

בכל קריאה מטפלים בתו אחד לפי מיקומו.

אם הוא התו המבוקש, מצרפים אותו לסוף תוצאת הרקורסיה, אחרת מצרפים אותו לפניה.

כך נשמר סדר יתר התווים.

### קוד הפתרון

<div dir="ltr">

```python
def move_character_to_end(text, char):
    def scan(i):
        if i == len(text):
            return ""
        rest = scan(i + 1)
        if text[i] == char:
            return rest + text[i]
        return text[i] + rest
    return scan(0)
```

</div>

---

## שאלה 2: מחרוזות וחילוץ תווים ייחודיים

### דרך הפתרון

סופרים את אותיות האנגלית ללא תלות בגודלן במעבר ראשון.

במעבר שני מחזירים את האות המקורית ואת האינדקס שלה רק אם ספירתה היא אחת.

### קוד הפתרון

<div dir="ltr">

```python
def unique_letter_positions(text):
    counts = {}
    for char in text:
        if "a" <= char <= "z" or "A" <= char <= "Z":
            letter = char.lower()
            counts[letter] = counts.get(letter, 0) + 1
    result = []
    for i, char in enumerate(text):
        if counts.get(char.lower(), 0) == 1 and (
                "a" <= char <= "z" or "A" <= char <= "Z"):
            result.append((char, i))
    return result
```

</div>

---

## שאלה 3: רשימות ומקטעים מאוזנים

### דרך הפתרון

מתייחסים לאחד כתרומה של אחד ולאפס כתרומה של מינוס אחד.

בכל פעם שהסכום המצטבר חוזר לאפס מצאנו מקטע מאוזן.

בודקים את כל ההתחלות תוך שמירה על ההתחלה הראשונה בשוויון.

### קוד הפתרון

<div dir="ltr">

```python
def longest_balanced_from(numbers, start):
    balance = 0
    best = 0
    for i in range(start, len(numbers)):
        balance += 1 if numbers[i] == 1 else -1
        if balance == 0:
            best = i - start + 1
    return best


def longest_balanced_segment(numbers):
    best_start, best_length = -1, 0
    for i in range(len(numbers)):
        length = longest_balanced_from(numbers, i)
        if length > best_length:
            best_start, best_length = i, length
    return best_start, best_length
```

</div>

---

## שאלה 4: מבני נתונים וניתוח סקרים

### דרך הפתרון

שומרים לכל משתתף רק את תשובתו התקינה האחרונה.

סופרים את הערכים במילון שהתחיל עם כל האפשרויות, כולל אלה שלא נבחרו.

בדוח מוצאים את האפשרויות המובילות ואת מספר המשיבים הכולל.

### קוד הפתרון

<div dir="ltr">

```python
def question_answer_counts(questions, answers, question_id):
    question = next((q for q in questions if q["id"] == question_id), None)
    if question is None:
        return {}
    counts = {option: 0 for option in question["options"]}
    last = {}
    for answer in answers:
        if answer["question_id"] == question_id and answer["answer"] in counts:
            last[answer["user_id"]] = answer["answer"]
    for option in last.values():
        counts[option] += 1
    return counts


def survey_leaders(questions, answers):
    result = {}
    for question in questions:
        i = question["id"]
        counts = question_answer_counts(questions, answers, i)
        highest = max(counts.values(), default=0)
        leaders = [option for option in counts if highest > 0 and counts[option] == highest]
        result[i] = (leaders, sum(counts.values()))
    return result
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן וכוללות בדיקת מצב הקלט כאשר נדרש עדכון במקום.

<div dir="ltr">

```python
def main():
    assert (move_character_to_end("banana", "a")) == ("bnnaaa"), "move_character_to_end example 1"
    assert (move_character_to_end("xaxbxc", "x")) == ("abcxxx"), "move_character_to_end example 2"
    assert (move_character_to_end("AaAa", "a")) == ("AAaa"), "move_character_to_end example 3"
    assert (move_character_to_end("hello", "z")) == ("hello"), "move_character_to_end example 4"
    assert (move_character_to_end("777", "7")) == ("777"), "move_character_to_end example 5"
    assert (move_character_to_end("", "a")) == (""), "move_character_to_end example 6"
    assert (unique_letter_positions("aB!aC")) == ([("B", 1), ("C", 4)]), "unique_letter_positions example 7"
    assert (unique_letter_positions("Data")) == ([("D", 0), ("t", 2)]), "unique_letter_positions example 8"
    assert (unique_letter_positions("A a B b")) == ([]), "unique_letter_positions example 9"
    assert (unique_letter_positions("12-x_Y")) == ([("x", 3), ("Y", 5)]), "unique_letter_positions example 10"
    assert (unique_letter_positions("")) == ([]), "unique_letter_positions example 11"
    numbers = [1, 1, 0, 1, 0, 0, 1]
    assert (longest_balanced_from(numbers, 0)) == (6), "longest_balanced_from example 12"
    assert (longest_balanced_from(numbers, 1)) == (6), "longest_balanced_from example 13"
    assert (longest_balanced_from(numbers, 2)) == (2), "longest_balanced_from example 14"
    assert (longest_balanced_from(numbers, 6)) == (0), "longest_balanced_from example 15"
    assert (longest_balanced_from([1, 1, 1], 0)) == (0), "longest_balanced_from example 16"
    assert (longest_balanced_segment([1, 1, 0, 1, 0, 0, 1])) == ((0, 6)), "longest_balanced_segment example 17"
    assert (longest_balanced_segment([1, 0, 1, 0])) == ((0, 4)), "longest_balanced_segment example 18"
    assert (longest_balanced_segment([1, 1, 0, 1])) == ((1, 2)), "longest_balanced_segment example 19"
    assert (longest_balanced_segment([0, 0, 0])) == ((-1, 0)), "longest_balanced_segment example 20"
    assert (longest_balanced_segment([])) == ((-1, 0)), "longest_balanced_segment example 21"
    questions = [ {"id": 1, "title": "Language", "options": ["Python", "Java", "C"]}, {"id": 2, "title": "Format", "options": ["Online", "Class"]}, {"id": 3, "title": "Time", "options": ["Morning", "Evening"]} ]
    answers = [ {"question_id": 1, "user_id": 10, "answer": "Java"}, {"question_id": 1, "user_id": 11, "answer": "Python"}, {"question_id": 1, "user_id": 10, "answer": "Python"}, {"question_id": 1, "user_id": 10, "answer": "Other"}, {"question_id": 1, "user_id": 12, "answer": "C"}, {"question_id": 2, "user_id": 10, "answer": "Online"}, {"question_id": 2, "user_id": 11, "answer": "Class"} ]
    assert (question_answer_counts(questions, answers, 1)) == ({"Python": 2, "Java": 0, "C": 1}), "question_answer_counts example 22"
    assert (question_answer_counts(questions, answers, 2)) == ({"Online": 1, "Class": 1}), "question_answer_counts example 23"
    assert (question_answer_counts(questions, answers, 3)) == ({"Morning": 0, "Evening": 0}), "question_answer_counts example 24"
    assert (question_answer_counts(questions, answers, 9)) == ({}), "question_answer_counts example 25"
    assert (survey_leaders(questions, answers)) == ({1: (["Python"], 3), 2: (["Online", "Class"], 2), 3: ([], 0)}), "survey_leaders example 26"
    assert (survey_leaders(questions, [])) == ({1: ([], 0), 2: ([], 0), 3: ([], 0)}), "survey_leaders example 27"
    assert (survey_leaders([], [])) == ({}), "survey_leaders example 28"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_044.md) | [כל המבחנים](README.md)

</div>
