<div dir="rtl">

# פתרון מבחן דוגמה 039

[חזרה למבחן](exam_039.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

כל קריאה מחשבת את ההפרש המוחלט של זוג סמוך אחד.

מקדמים אינדקס במקום לחתוך את הרשימה.

### קוד הפתרון

<div dir="ltr">

```python
def total_adjacent_variation(numbers):
    def scan(i):
        if i + 1 >= len(numbers):
            return 0
        return abs(numbers[i] - numbers[i + 1]) + scan(i + 1)
    return scan(0)
```

</div>

---

## שאלה 2: מחרוזות ועדכון קודים

### דרך הפתרון

סורקים רצפי ספרות וממירים כל רצף בנפרד.

לאחר הוספת הערך משתמשים בהשלמת אפסים משמאל רק אם התוצאה קצרה מהרצף המקורי.

### קוד הפתרון

<div dir="ltr">

```python
def replace_numeric_blocks(text, offset):
    result = []
    i = 0
    while i < len(text):
        if text[i].isdigit():
            j = i + 1
            while j < len(text) and text[j].isdigit():
                j += 1
            result.append(str(int(text[i:j]) + offset).zfill(j - i))
            i = j
        else:
            result.append(text[i])
            i += 1
    return "".join(result)
```

</div>

---

## שאלה 3: רשימות ובחירת פריטים לפי יעד

### דרך הפתרון

בוחרים את הארגז הכבד ביותר שאינו בקבוצת האינדקסים שנבחרו.

שומרים את סדר הבחירה ומצטברים משקלים עד להגעה ליעד.

כישלון מחזיר רשימה ריקה ולא בחירה חלקית.

### קוד הפתרון

<div dir="ltr">

```python
def heaviest_unused_index(weights, selected_indices):
    best = -1
    for i in range(len(weights)):
        if i not in selected_indices and (best == -1 or weights[i] > weights[best]):
            best = i
    return best


def select_boxes_for_target(weights, target):
    selected = set()
    result = []
    total = 0
    while total < target:
        i = heaviest_unused_index(weights, selected)
        if i == -1:
            return [], -1
        selected.add(i)
        result.append(i)
        total += weights[i]
    return result, total
```

</div>

---

## שאלה 4: מבני נתונים וניתוח ביצועי מוקד

### דרך הפתרון

סופרים לכל נציג שיחות, שיחות שנפתרו ושיחות שנפתרו בזמן.

משווים שיעורי הצלחה באמצעות כפל בהצלבה כדי להימנע משגיאות השוואת מספרים עשרוניים, ומחשבים את המנה רק בתוצאה.

### קוד הפתרון

<div dir="ltr">

```python
def agent_performance(agents, calls, agent_id):
    agent = next((a for a in agents if a["id"] == agent_id), None)
    if agent is None:
        return -1, -1, -1
    total = resolved = timely = 0
    for call in calls:
        if call["agent_id"] == agent_id:
            total += 1
            if call["resolved"]:
                resolved += 1
                if call["duration"] <= agent["limit"]:
                    timely += 1
    return total, resolved, timely


def top_service_agents(agents, calls, minimum_calls):
    names = []
    best_good, best_total = 0, 1
    for agent in agents:
        total, resolved, good = agent_performance(agents, calls, agent["id"])
        if total >= minimum_calls:
            left, right = good * best_total, best_good * total
            if not names or left > right:
                names = [agent["name"]]
                best_good, best_total = good, total
            elif left == right:
                names.append(agent["name"])
    return names, best_good / best_total
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן וכוללות בדיקת מצב הקלט כאשר נדרש עדכון במקום.

<div dir="ltr">

```python
def main():
    assert (total_adjacent_variation([2, 7, 4, 4, 9])) == (13), "total_adjacent_variation example 1"
    assert (total_adjacent_variation([-3, 2, -1])) == (8), "total_adjacent_variation example 2"
    assert (total_adjacent_variation([5, 5, 5])) == (0), "total_adjacent_variation example 3"
    assert (total_adjacent_variation([4, 1])) == (3), "total_adjacent_variation example 4"
    assert (total_adjacent_variation([7])) == (0), "total_adjacent_variation example 5"
    assert (total_adjacent_variation([])) == (0), "total_adjacent_variation example 6"
    assert (replace_numeric_blocks("AB009-CD99", 1)) == ("AB010-CD100"), "replace_numeric_blocks example 7"
    assert (replace_numeric_blocks("x000y7", 5)) == ("x005y12"), "replace_numeric_blocks example 8"
    assert (replace_numeric_blocks("123-004", 0)) == ("123-004"), "replace_numeric_blocks example 9"
    assert (replace_numeric_blocks("v9.09.999", 1)) == ("v10.10.1000"), "replace_numeric_blocks example 10"
    assert (replace_numeric_blocks("no digits", 10)) == ("no digits"), "replace_numeric_blocks example 11"
    assert (replace_numeric_blocks("", 1)) == (""), "replace_numeric_blocks example 12"
    weights = [4, 9, 3, 9, 6]
    assert (heaviest_unused_index(weights, set())) == (1), "heaviest_unused_index example 13"
    assert (heaviest_unused_index(weights, {1})) == (3), "heaviest_unused_index example 14"
    assert (heaviest_unused_index(weights, {1, 3})) == (4), "heaviest_unused_index example 15"
    assert (heaviest_unused_index(weights, {0, 1, 3, 4})) == (2), "heaviest_unused_index example 16"
    assert (heaviest_unused_index(weights, {0, 1, 2, 3, 4})) == (-1), "heaviest_unused_index example 17"
    assert (heaviest_unused_index([], set())) == (-1), "heaviest_unused_index example 18"
    assert (select_boxes_for_target(weights, 15)) == (([1, 3], 18)), "select_boxes_for_target example 19"
    assert (select_boxes_for_target(weights, 24)) == (([1, 3, 4], 24)), "select_boxes_for_target example 20"
    assert (select_boxes_for_target(weights, 4)) == (([1], 9)), "select_boxes_for_target example 21"
    assert (select_boxes_for_target(weights, 31)) == (([1, 3, 4, 0, 2], 31)), "select_boxes_for_target example 22"
    assert (select_boxes_for_target(weights, 32)) == (([], -1)), "select_boxes_for_target example 23"
    assert (select_boxes_for_target(weights, 0)) == (([], 0)), "select_boxes_for_target example 24"
    assert (select_boxes_for_target([], 5)) == (([], -1)), "select_boxes_for_target example 25"
    agents = [ {"id": 1, "name": "Dana", "limit": 8}, {"id": 2, "name": "Avi", "limit": 5}, {"id": 3, "name": "Noa", "limit": 10} ]
    calls = [ {"id": 101, "agent_id": 1, "duration": 7, "resolved": True}, {"id": 102, "agent_id": 1, "duration": 9, "resolved": True}, {"id": 103, "agent_id": 1, "duration": 5, "resolved": False}, {"id": 104, "agent_id": 2, "duration": 5, "resolved": True}, {"id": 105, "agent_id": 2, "duration": 3, "resolved": True}, {"id": 106, "agent_id": 2, "duration": 9, "resolved": False} ]
    assert (agent_performance(agents, calls, 1)) == ((3, 2, 1)), "agent_performance example 26"
    assert (agent_performance(agents, calls, 2)) == ((3, 2, 2)), "agent_performance example 27"
    assert (agent_performance(agents, calls, 3)) == ((0, 0, 0)), "agent_performance example 28"
    assert (agent_performance(agents, calls, 9)) == ((-1, -1, -1)), "agent_performance example 29"
    assert (top_service_agents(agents, calls, 3)) == ((["Avi"], 2 / 3)), "top_service_agents example 30"
    assert (top_service_agents(agents, calls, 4)) == (([], 0)), "top_service_agents example 31"
    assert (top_service_agents(agents, [], 1)) == (([], 0)), "top_service_agents example 32"
    assert (top_service_agents(agents, [calls[0], calls[3]], 1)) == ((["Dana", "Avi"], 1.0)), "top_service_agents example 33"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_039.md) | [כל המבחנים](README.md)

</div>
