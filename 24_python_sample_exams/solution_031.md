<div dir="rtl">

# פתרון מבחן דוגמה 031

[חזרה למבחן](exam_031.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

משווים את שני קצות הרשימה ומתקדמים פנימה באמצעות שני אינדקסים.

עוצרים כאשר האינדקסים נפגשים או עוברים זה את זה.

### קוד הפתרון

<div dir="ltr">

```python
def symmetry_distance(numbers):
    def scan(left, right):
        if left >= right:
            return 0
        return abs(numbers[left] - numbers[right]) + scan(left + 1, right - 1)

    return scan(0, len(numbers) - 1)
```

</div>

---

## שאלה 2: מחרוזות ופענוח טווחים

### דרך הפתרון

מפרידים את המקטעים לפי פסיקים ומרחיבים כל טווח בכיוון המתאים.

שומרים קבוצה של מספרים שכבר הופיעו ורשימה עבור סדר ההופעה הראשון.

### קוד הפתרון

<div dir="ltr">

```python
def expand_unique_ranges(text):
    result = []
    seen = set()
    for part in text.split(","):
        if part.strip():
            bounds = part.split("-")
            first = int(bounds[0])
            last = int(bounds[-1])
            step = 1 if first <= last else -1
            for value in range(first, last + step, step):
                if value not in seen:
                    seen.add(value)
                    result.append(value)
    return result
```

</div>

---

## שאלה 3: מטריצות וסריקה ספירלית

### דרך הפתרון

קוראים את ארבע צלעות המסגרת בכיוון השעון ללא כפילות בפינות.

מטפלים בנפרד במצבים של שורה או עמודה יחידה.

מצמצמים את הגבולות אחרי כל מסגרת עד שאין עוד תאים.

### קוד הפתרון

<div dir="ltr">

```python
def read_matrix_ring(matrix, top, left, bottom, right):
    result = []
    for c in range(left, right + 1):
        result.append(matrix[top][c])
    for r in range(top + 1, bottom + 1):
        result.append(matrix[r][right])
    if bottom > top:
        for c in range(right - 1, left - 1, -1):
            result.append(matrix[bottom][c])
    if right > left:
        for r in range(bottom - 1, top, -1):
            result.append(matrix[r][left])
    return result


def spiral_order(matrix):
    if not matrix or not matrix[0]:
        return []
    top, left = 0, 0
    bottom, right = len(matrix) - 1, len(matrix[0]) - 1
    result = []
    while top <= bottom and left <= right:
        result.extend(read_matrix_ring(matrix, top, left, bottom, right))
        top += 1
        left += 1
        bottom -= 1
        right -= 1
    return result
```

</div>

---

## שאלה 4: מבני נתונים והשוואת ספקים

### דרך הפתרון

סורקים ספקים בסדר המאגר ובודקים הצעה המספיקה לכמות המבוקשת.

בוחרים מחיר כולל מזערי.

בסעיף ב מאחדים תחילה את כל הדרישות לאותו מוצר ורק לאחר מכן בוחרים ספק אחד לכל מוצר.

### קוד הפתרון

<div dir="ltr">

```python
def best_supplier(suppliers, offers, product_id, quantity):
    best_id = -1
    best_price = None
    for supplier in suppliers:
        for offer in offers:
            if (offer["supplier_id"] == supplier["id"]
                    and offer["product_id"] == product_id
                    and offer["stock"] >= quantity):
                price = offer["price"] * quantity
                if best_price is None or price < best_price:
                    best_id = supplier["id"]
                    best_price = price
    return best_id, 0 if best_price is None else best_price


def procurement_plan(suppliers, offers, requests):
    required = {}
    for i, quantity in requests:
        required[i] = required.get(i, 0) + quantity
    names = {supplier["id"]: supplier["name"] for supplier in suppliers}
    totals = {}
    missing = []
    for i, quantity in required.items():
        supplier, cost = best_supplier(suppliers, offers, i, quantity)
        if supplier == -1:
            missing.append(i)
        else:
            name = names[supplier]
            totals[name] = totals.get(name, 0) + cost
    return totals, missing
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן.

<div dir="ltr">

```python
def main():
    assert (symmetry_distance([3, 8, 2, 6])) == (9), "symmetry_distance example 1"
    assert (symmetry_distance([1, 4, 9, 4, 1])) == (0), "symmetry_distance example 2"
    assert (symmetry_distance([-5, 2, 3])) == (8), "symmetry_distance example 3"
    assert (symmetry_distance([1, 10])) == (9), "symmetry_distance example 4"
    assert (symmetry_distance([7])) == (0), "symmetry_distance example 5"
    assert (symmetry_distance([])) == (0), "symmetry_distance example 6"
    assert (expand_unique_ranges("1-4, 3-6, 9")) == ([1, 2, 3, 4, 5, 6, 9]), "expand_unique_ranges example 7"
    assert (expand_unique_ranges("5-2, 1, 3")) == ([5, 4, 3, 2, 1]), "expand_unique_ranges example 8"
    assert (expand_unique_ranges("2, 4-4, 2, 7")) == ([2, 4, 7]), "expand_unique_ranges example 9"
    assert (expand_unique_ranges(" 10 - 12 , , 11 ")) == ([10, 11, 12]), "expand_unique_ranges example 10"
    assert (expand_unique_ranges("")) == ([]), "expand_unique_ranges example 11"
    matrix = [ [1,  2,  3,  4], [5,  6,  7,  8], [9, 10, 11, 12] ]
    assert (read_matrix_ring(matrix, 0, 0, 2, 3)) == ([1, 2, 3, 4, 8, 12, 11, 10, 9, 5]), "read_matrix_ring example 12"
    assert (read_matrix_ring(matrix, 1, 1, 1, 2)) == ([6, 7]), "read_matrix_ring example 13"
    assert (read_matrix_ring(matrix, 0, 2, 2, 2)) == ([3, 7, 11]), "read_matrix_ring example 14"
    assert (read_matrix_ring(matrix, 1, 1, 1, 1)) == ([6]), "read_matrix_ring example 15"
    assert (read_matrix_ring(matrix, 0, 1, 1, 3)) == ([2, 3, 4, 8, 7, 6]), "read_matrix_ring example 16"
    assert (spiral_order(matrix)) == ([1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]), "spiral_order example 17"
    assert (spiral_order([ [1, 2, 3], [4, 5, 6], [7, 8, 9] ])) == ([1, 2, 3, 6, 9, 8, 7, 4, 5]), "spiral_order example 18"
    assert (spiral_order([[1, 2, 3]])) == ([1, 2, 3]), "spiral_order example 19"
    assert (spiral_order([[1], [2], [3]])) == ([1, 2, 3]), "spiral_order example 20"
    assert (spiral_order([[4, 4], [4, 4]])) == ([4, 4, 4, 4]), "spiral_order example 21"
    assert (spiral_order([[], []])) == ([]), "spiral_order example 22"
    assert (spiral_order([])) == ([]), "spiral_order example 23"
    suppliers = [ {"id": 1, "name": "Alpha"}, {"id": 2, "name": "Beta"}, {"id": 3, "name": "Gamma"} ]
    offers = [ {"supplier_id": 1, "product_id": 101, "price": 8, "stock": 10}, {"supplier_id": 2, "product_id": 101, "price": 6, "stock": 4}, {"supplier_id": 3, "product_id": 101, "price": 8, "stock": 20}, {"supplier_id": 1, "product_id": 102, "price": 5, "stock": 3}, {"supplier_id": 2, "product_id": 102, "price": 7, "stock": 15}, {"supplier_id": 3, "product_id": 103, "price": 4, "stock": 2} ]
    assert (best_supplier(suppliers, offers, 101, 3)) == ((2, 18)), "best_supplier example 24"
    assert (best_supplier(suppliers, offers, 101, 6)) == ((1, 48)), "best_supplier example 25"
    assert (best_supplier(suppliers, offers, 101, 12)) == ((3, 96)), "best_supplier example 26"
    assert (best_supplier(suppliers, offers, 102, 5)) == ((2, 35)), "best_supplier example 27"
    assert (best_supplier(suppliers, offers, 103, 3)) == ((-1, 0)), "best_supplier example 28"
    assert (best_supplier(suppliers, offers, 999, 1)) == ((-1, 0)), "best_supplier example 29"
    requests = [(101, 3), (102, 5), (101, 3), (103, 3)]
    assert (procurement_plan(suppliers, offers, requests)) == (({"Alpha": 48, "Beta": 35}, [103])), "procurement_plan example 30"
    assert (procurement_plan(suppliers, offers, [(101, 3), (102, 5)])) == (({"Beta": 53}, [])), "procurement_plan example 31"
    assert (procurement_plan(suppliers, offers, [(103, 1), (101, 12)])) == (({"Gamma": 100}, [])), "procurement_plan example 32"
    assert (procurement_plan(suppliers, offers, [(999, 1), (103, 3)])) == (({}, [999, 103])), "procurement_plan example 33"
    assert (procurement_plan(suppliers, offers, [])) == (({}, [])), "procurement_plan example 34"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_031.md) | [כל המבחנים](README.md)

</div>
