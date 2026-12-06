<div dir="rtl">

# פתרון מבחן דוגמה 014

[חזרה למבחן](exam_014.md) | [כל המבחנים](README.md)

---

מומלץ לנסות לפתור כל שאלה באופן עצמאי לפני צפייה בפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

סורקים את הספרות מימין לשמאל ושומרים אם הספרה הקודמת הייתה אפס.

קבוצה חדשה נספרת רק במעבר מספרה שאינה אפס לאפס.

במקרה המיוחד של המספר 0 קיימת קבוצה אחת.

### קוד הפתרון

<div dir="ltr">

```python
def count_zero_groups(num):
    if num == 0:
        return 1

    def count(value, previous_zero):
        if value == 0:
            return 0
        is_zero = value % 10 == 0
        added = int(is_zero and not previous_zero)
        return added + count(value // 10, is_zero)

    return count(num, False)
```

</div>

---

## שאלה 2: מחרוזות

### דרך הפתרון

מפצלים את הטקסט למילים ומשווים כל מילה למילה הקודמת ללא תלות בגודל האותיות.

שומרים את המילה המקורית הראשונה בכל רצף.

### קוד הפתרון

<div dir="ltr">

```python
def clean_repeated_words(text):
    result = []
    for word in text.split():
        if not result or word.lower() != result[-1].lower():
            result.append(word)
    return " ".join(result)
```

</div>

---

## שאלה 3: מטריצות ונקודות אוכף

### דרך הפתרון

תא אוכף הוא ערך מרבי בשורה וערך מזערי בעמודה.

בודקים את שני התנאים כולל שוויון, ואז אוספים את כל התאים המתאימים בסדר הסריקה.

### קוד הפתרון

<div dir="ltr">

```python
def is_saddle_cell(matrix, row, col):
    value = matrix[row][col]
    return all(value >= x for x in matrix[row]) and all(value <= line[col] for line in matrix)


def find_saddle_cells(matrix):
    result = []
    for r in range(len(matrix)):
        for c in range(len(matrix[r])):
            if is_saddle_cell(matrix, r, c):
                result.append((r, c, matrix[r][c]))
    return result
```

</div>

---

## שאלה 4: מבני נתונים ותכנון מסלולי נסיעה

### דרך הפתרון

ממירים שמות תחנות למזהים ובודקים אם תחנת המוצא מופיעה לפני היעד באותו קו.

מבין הקווים הישירים שומרים את כל מספרי הקווים בעלי המחיר הנמוך ביותר.

### קוד הפתרון

<div dir="ltr">

```python
def direct_route_ids(stops, routes, origin_name, destination_name):
    ids = {s["name"]: s["id"] for s in stops}
    if origin_name == destination_name or origin_name not in ids or destination_name not in ids:
        return []
    origin, destination = ids[origin_name], ids[destination_name]
    result = []
    for route in routes:
        line = route["stops"]
        if origin in line and destination in line:
            if line.index(origin) < line.index(destination):
                result.append(route["id"])
    return result


def cheapest_direct_routes(stops, routes, origin_name, destination_name):
    ids = set(direct_route_ids(stops, routes, origin_name, destination_name))
    eligible = [r for r in routes if r["id"] in ids]
    if not eligible:
        return []
    best = min(r["fare"] for r in eligible)
    return [r["number"] for r in eligible if r["fare"] == best]
```

</div>

---

## בדיקות הרצה

<div dir="ltr">

```python
def main():
    assert count_zero_groups(10020400) == 3
    assert count_zero_groups(70000) == 1
    assert count_zero_groups(101010) == 3
    assert count_zero_groups(1234) == 0
    assert count_zero_groups(0) == 1
    assert clean_repeated_words("Hello hello HELLO world world") == "Hello world"
    assert clean_repeated_words("  Go go STOP stop go ") == "Go STOP go"
    assert clean_repeated_words("yes yes, yes, YES") == "yes yes, YES"
    assert clean_repeated_words("   ") == ""
    matrix = [[2, 5, 1], [3, 5, 4], [6, 8, 7]]
    assert is_saddle_cell(matrix, 0, 1)
    assert is_saddle_cell(matrix, 1, 1)
    assert not is_saddle_cell(matrix, 2, 1)
    assert find_saddle_cells(matrix) == [(0, 1, 5), (1, 1, 5)]
    assert find_saddle_cells([[1, 2], [2, 1]]) == []
    assert find_saddle_cells([[4, 4], [4, 4]]) == [(0, 0, 4), (0, 1, 4), (1, 0, 4), (1, 1, 4)]
    assert find_saddle_cells([[], []]) == []
    stops = [{"id": i, "name": n} for i, n in [(1, "Central"), (2, "Park"), (3, "Museum"), (4, "Station"), (5, "Market")]]
    routes = [{"id": i, "number": n, "fare": f, "stops": s} for i, n, f, s in [(101, "10", 8, [1, 2, 3, 4]), (102, "20", 6, [1, 5, 4]), (103, "30", 6, [4, 3, 1]), (104, "40", 6, [2, 1, 4])]]
    assert direct_route_ids(stops, routes, "Central", "Station") == [101, 102, 104]
    assert direct_route_ids(stops, routes, "Station", "Central") == [103]
    assert direct_route_ids(stops, routes, "Park", "Market") == []
    assert direct_route_ids(stops, routes, "Central", "Central") == []
    assert cheapest_direct_routes(stops, routes, "Central", "Station") == ["20", "40"]
    assert cheapest_direct_routes(stops, routes, "Station", "Central") == ["30"]
    assert cheapest_direct_routes(stops, routes, "Unknown", "Park") == []
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_014.md) | [כל המבחנים](README.md)

</div>
