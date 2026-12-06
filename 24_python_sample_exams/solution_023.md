<div dir="rtl">

# פתרון מבחן דוגמה 023

[חזרה למבחן](exam_023.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה והמרת בסיס

### דרך הפתרון

בכל קריאה מסירים את ספרת הבסיס השלישי הימנית באמצעות חלוקה ב־3.

מצרפים את השארית לתוצאה הרקורסיבית באמצעות כפל ב־10.

### קוד הפתרון

<div dir="ltr">

```python
def to_ternary_number(num):
    if num < 3:
        return num
    return to_ternary_number(num // 3) * 10 + num % 3
```

</div>

---

## שאלה 2: מחרוזות וחישוב ביטויים

### דרך הפתרון

צוברים ספרות למספר נוכחי ומחשבים את ערכו כשמגיעים לסימן פעולה.

שומרים את סימן המספר הבא וממשיכים משמאל לימין.

### קוד הפתרון

<div dir="ltr">

```python
def evaluate_add_subtract(expression):
    total = 0
    number = ""
    sign = 1
    for char in expression.replace(" ", ""):
        if char in "+-":
            total += sign * int(number)
            number = ""
            sign = 1 if char == "+" else -1
        else:
            number += char
    return total + sign * int(number)
```

</div>

---

## שאלה 3: מטריצות וכפל מטריצות

### דרך הפתרון

עבור כל תא בתוצאה מחברים מכפלות של ערכים מקבילים בשורה ובעמודה.

לאחר אימות הממדים בונים מטריצה חדשה בעזרת סעיף א.

### קוד הפתרון

<div dir="ltr">

```python
def product_cell(first, second, row, col):
    total = 0
    for k in range(len(second)):
        total += first[row][k] * second[k][col]
    return total


def multiply_matrices(first, second):
    if not first or not second or not first[0] or not second[0]:
        return []
    if len(first[0]) != len(second):
        return []
    result = []
    for r in range(len(first)):
        row = []
        for c in range(len(second[0])):
            row.append(product_cell(first, second, r, c))
        result.append(row)
    return result
```

</div>

---

## שאלה 4: מבני נתונים ותוצאות הצבעה

### דרך הפתרון

מאתחלים ספירה לכל מועמד ושומרים את מזהי המצביעים שקולם התקבל.

קול לא תקין אינו צורך את זכות ההצבעה.

לאחר מכן מאחדים את ספירות המועמדים לפי קבוצות ובוחרים את כל המובילות.

### קוד הפתרון

<div dir="ltr">

```python
def valid_vote_counts(candidates, votes):
    counts = {candidate["id"]: 0 for candidate in candidates}
    seen = set()
    for vote in votes:
        voter = vote["voter_id"]
        candidate = vote["candidate_id"]
        if voter not in seen and candidate in counts:
            counts[candidate] += 1
            seen.add(voter)
    return counts


def winning_groups(candidates, votes):
    counts = valid_vote_counts(candidates, votes)
    groups = {}
    for candidate in candidates:
        group = candidate["group"]
        groups[group] = groups.get(group, 0) + counts[candidate["id"]]
    highest = max(groups.values(), default=0)
    return [group for group in groups if highest > 0 and groups[group] == highest]
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן.

<div dir="ltr">

```python
def main():
    assert (to_ternary_number(0)) == (0), "to_ternary_number example 1"
    assert (to_ternary_number(2)) == (2), "to_ternary_number example 2"
    assert (to_ternary_number(3)) == (10), "to_ternary_number example 3"
    assert (to_ternary_number(8)) == (22), "to_ternary_number example 4"
    assert (to_ternary_number(10)) == (101), "to_ternary_number example 5"
    assert (to_ternary_number(27)) == (1000), "to_ternary_number example 6"
    assert (to_ternary_number(50)) == (1212), "to_ternary_number example 7"
    assert (evaluate_add_subtract("12+3-5+20")) == (30), "evaluate_add_subtract example 8"
    assert (evaluate_add_subtract(" 7 - 10 ")) == (-3), "evaluate_add_subtract example 9"
    assert (evaluate_add_subtract("100")) == (100), "evaluate_add_subtract example 10"
    assert (evaluate_add_subtract("0-0+5")) == (5), "evaluate_add_subtract example 11"
    assert (evaluate_add_subtract("20-3-4")) == (13), "evaluate_add_subtract example 12"
    assert (evaluate_add_subtract("001+09-2")) == (8), "evaluate_add_subtract example 13"
    first = [ [1, 2, 3], [4, 0, 2] ]
    second = [ [2, 1], [3, 0], [1, 5] ]
    assert (product_cell(first, second, 0, 0)) == (11), "product_cell example 14"
    assert (product_cell(first, second, 0, 1)) == (16), "product_cell example 15"
    assert (product_cell(first, second, 1, 0)) == (10), "product_cell example 16"
    assert (product_cell(first, second, 1, 1)) == (14), "product_cell example 17"
    assert (multiply_matrices(first, second)) == ([ [11, 16], [10, 14] ]), "multiply_matrices example 18"
    assert (multiply_matrices([[2, -1]], [[3], [4]])) == ([[2]]), "multiply_matrices example 19"
    assert (multiply_matrices([[2, 1]], [[1, 0], [0, 1]])) == ([[2, 1]]), "multiply_matrices example 20"
    assert (multiply_matrices([[1, 2]], [[3, 4]])) == ([]), "multiply_matrices example 21"
    assert (multiply_matrices([], second)) == ([]), "multiply_matrices example 22"
    assert (multiply_matrices([[]], second)) == ([]), "multiply_matrices example 23"
    candidates = [ {"id": 11, "name": "Dana", "group": 1}, {"id": 12, "name": "Avi", "group": 1}, {"id": 13, "name": "Noa", "group": 2}, {"id": 14, "name": "Eli", "group": 3} ]
    votes = [ {"voter_id": 1, "candidate_id": 99}, {"voter_id": 2, "candidate_id": 11}, {"voter_id": 1, "candidate_id": 13}, {"voter_id": 2, "candidate_id": 12}, {"voter_id": 3, "candidate_id": 12}, {"voter_id": 4, "candidate_id": 13}, {"voter_id": 5, "candidate_id": 11}, {"voter_id": 6, "candidate_id": 13} ]
    assert (valid_vote_counts(candidates, votes)) == ({11: 2, 12: 1, 13: 3, 14: 0}), "valid_vote_counts example 24"
    assert (valid_vote_counts(candidates, [])) == ({11: 0, 12: 0, 13: 0, 14: 0}), "valid_vote_counts example 25"
    assert (valid_vote_counts([], votes)) == ({}), "valid_vote_counts example 26"
    assert (winning_groups(candidates, votes)) == ([1, 2]), "winning_groups example 27"
    assert (winning_groups(candidates, [ {"voter_id": 1, "candidate_id": 14} ])) == ([3]), "winning_groups example 28"
    assert (winning_groups(candidates, [])) == ([]), "winning_groups example 29"
    assert (winning_groups(candidates, [ {"voter_id": 1, "candidate_id": 999} ])) == ([]), "winning_groups example 30"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_023.md) | [כל המבחנים](README.md)

</div>
