<div dir="rtl">

# פתרון מבחן דוגמה 041

[חזרה למבחן](exam_041.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

בכל תא פנוי סופרים את המסלולים דרך התא מימין ודרך התא שמתחתיו.

תא חסום או מיקום מחוץ למטריצה מחזירים אפס.

הגעה ליעד פנוי תורמת מסלול אחד.

### קוד הפתרון

<div dir="ltr">

```python
def count_grid_paths(grid):
    if not grid or not grid[0]:
        return 0
    rows, cols = len(grid), len(grid[0])

    def count(r, c):
        if r >= rows or c >= cols or grid[r][c] == 1:
            return 0
        if r == rows - 1 and c == cols - 1:
            return 1
        return count(r + 1, c) + count(r, c + 1)

    return count(0, 0)
```

</div>

---

## שאלה 2: מחרוזות והחלפת מילים שלמות

### דרך הפתרון

קוראים כל רצף של אותיות באנגלית ומחליפים אותו רק אם המילה השלמה מתאימה.

מעתיקים את המפרידים כפי שהם, בלי לסרוק מחדש את הטקסט שהוכנס.

### קוד הפתרון

<div dir="ltr">

```python
def replace_whole_words(text, target, replacement):
    result = []
    i = 0
    target = target.lower()
    while i < len(text):
        if "a" <= text[i] <= "z" or "A" <= text[i] <= "Z":
            j = i + 1
            while j < len(text) and ("a" <= text[j] <= "z" or "A" <= text[j] <= "Z"):
                j += 1
            word = text[i:j]
            result.append(replacement if word.lower() == target else word)
            i = j
        else:
            result.append(text[i])
            i += 1
    return "".join(result)
```

</div>

---

## שאלה 3: רשימות וסימולציית ביטול פעולות

### דרך הפתרון

שתי הרשימות משמשות כמחסניות.

ביטול ושחזור מעבירים את הערך האחרון בין הרשימות, והוספה מנקה את היסטוריית הביטולים.

הסימולציה מפעילה את סעיף א וסופרת כישלונות.

### קוד הפתרון

<div dir="ltr">

```python
def apply_history_action(active, undone, action):
    kind, value = action
    if kind == "ADD":
        active.append(value)
        undone.clear()
        return True
    if kind == "UNDO" and active:
        undone.append(active.pop())
        return True
    if kind == "REDO" and undone:
        active.append(undone.pop())
        return True
    return False


def simulate_edit_history(actions):
    active = []
    undone = []
    failures = 0
    for action in actions:
        if not apply_history_action(active, undone, action):
            failures += 1
    return active, undone, failures
```

</div>

---

## שאלה 4: מבני נתונים ותפוסה לאורך מסלול

### דרך הפתרון

ממפים את התחנות למיקומן בקו.

כל כרטיס מוסיף נוסעים לכל קטע מתחנת העלייה ועד לפני תחנת הירידה.

בסיכום מחזירים רק חריגות חיוביות מעל הקיבולת.

### קוד הפתרון

<div dir="ltr">

```python
def segment_loads(lines, tickets, line_id):
    line = next((line for line in lines if line["id"] == line_id), None)
    if line is None:
        return []
    positions = {name: i for i, name in enumerate(line["stops"])}
    loads = [0] * (len(positions) - 1)
    for ticket in tickets:
        if ticket["line_id"] == line_id:
            for i in range(positions[ticket["from"]], positions[ticket["to"]]):
                loads[i] += ticket["passengers"]
    return loads


def overloaded_segments(lines, tickets):
    result = {}
    for line in lines:
        loads = segment_loads(lines, tickets, line["id"])
        stops = line["stops"]
        result[line["name"]] = [(stops[i], stops[i + 1], load - line["capacity"])
                                for i, load in enumerate(loads)
                                if load > line["capacity"]]
    return result
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן וכוללות בדיקת מצב הקלט כאשר נדרש עדכון במקום.

<div dir="ltr">

```python
def main():
    assert (count_grid_paths([[0, 0], [0, 0]])) == (2), "count_grid_paths example 1"
    assert (count_grid_paths([[0, 0, 0], [0, 1, 0], [0, 0, 0]])) == (2), "count_grid_paths example 2"
    assert (count_grid_paths([[0, 0, 0], [0, 0, 0], [0, 0, 0]])) == (6), "count_grid_paths example 3"
    assert (count_grid_paths([[0, 1], [1, 0]])) == (0), "count_grid_paths example 4"
    assert (count_grid_paths([[0]])) == (1), "count_grid_paths example 5"
    assert (count_grid_paths([[1]])) == (0), "count_grid_paths example 6"
    assert (count_grid_paths([])) == (0), "count_grid_paths example 7"
    assert (replace_whole_words("Cat, cat! scatter CAT", "cat", "dog")) == ("dog, dog! scatter dog"), "replace_whole_words example 8"
    assert (replace_whole_words("a1A-aa", "a", "X")) == ("X1X-aa"), "replace_whole_words example 9"
    assert (replace_whole_words("One  TWO one", "ONE", "")) == ("  TWO "), "replace_whole_words example 10"
    assert (replace_whole_words("go go", "go", "go now")) == ("go now go now"), "replace_whole_words example 11"
    assert (replace_whole_words("", "cat", "dog")) == (""), "replace_whole_words example 12"
    active = [3, 8]
    undone = []
    assert (apply_history_action(active, undone, ("UNDO", None))) == (True), "apply_history_action example 13"
    assert (active) == ([3]), "apply_history_action state example 14"
    assert (undone) == ([8]), "apply_history_action state example 15"
    assert (apply_history_action(active, undone, ("REDO", None))) == (True), "apply_history_action example 16"
    assert (active) == ([3, 8]), "apply_history_action state example 17"
    assert (undone) == ([]), "apply_history_action state example 18"
    assert (apply_history_action(active, undone, ("REDO", None))) == (False), "apply_history_action example 19"
    assert (apply_history_action(active, undone, ("UNDO", None))) == (True), "apply_history_action example 20"
    assert (apply_history_action(active, undone, ("ADD", 5))) == (True), "apply_history_action example 21"
    assert (active) == ([3, 5]), "apply_history_action state example 22"
    assert (undone) == ([]), "apply_history_action state example 23"
    actions = [ ("UNDO", None), ("ADD", 3), ("ADD", 8), ("UNDO", None), ("UNDO", None), ("REDO", None), ("ADD", 5), ("REDO", None) ]
    assert (simulate_edit_history(actions)) == (([3, 5], [], 2)), "simulate_edit_history example 24"
    assert (simulate_edit_history([("ADD", 7), ("UNDO", None)])) == (([], [7], 0)), "simulate_edit_history example 25"
    assert (simulate_edit_history([ ("ADD", 1), ("ADD", 2), ("UNDO", None), ("UNDO", None) ])) == (([], [2, 1], 0)), "simulate_edit_history example 26"
    assert (simulate_edit_history([])) == (([], [], 0)), "simulate_edit_history example 27"
    lines = [ {"id": 1, "name": "Red", "capacity": 5, "stops": ["A", "B", "C", "D"]}, {"id": 2, "name": "Blue", "capacity": 4, "stops": ["X", "Y", "Z"]} ]
    tickets = [ {"line_id": 1, "from": "A", "to": "C", "passengers": 3}, {"line_id": 1, "from": "B", "to": "D", "passengers": 4}, {"line_id": 1, "from": "C", "to": "D", "passengers": 1}, {"line_id": 2, "from": "X", "to": "Y", "passengers": 4}, {"line_id": 2, "from": "Y", "to": "Z", "passengers": 2} ]
    assert (segment_loads(lines, tickets, 1)) == ([3, 7, 5]), "segment_loads example 28"
    assert (segment_loads(lines, tickets, 2)) == ([4, 2]), "segment_loads example 29"
    assert (segment_loads(lines, [], 1)) == ([0, 0, 0]), "segment_loads example 30"
    assert (segment_loads(lines, tickets, 9)) == ([]), "segment_loads example 31"
    assert (overloaded_segments(lines, tickets)) == ({"Red": [("B", "C", 2)], "Blue": []}), "overloaded_segments example 32"
    assert (overloaded_segments(lines, [])) == ({"Red": [], "Blue": []}), "overloaded_segments example 33"
    assert (overloaded_segments([], [])) == ({}), "overloaded_segments example 34"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_041.md) | [כל המבחנים](README.md)

</div>
