<div dir="rtl">

# פתרון מבחן דוגמה 015

[חזרה למבחן](exam_015.md) | [כל המבחנים](README.md)

---

מומלץ לנסות לפתור כל שאלה באופן עצמאי לפני צפייה בפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

פונקציית העזר הרקורסיבית מעדכנת את אורך הרצף החיובי הנוכחי ואת השיא שנמצא.

אפס או מספר שלילי מאפסים רק את אורך הרצף הנוכחי.

### קוד הפתרון

<div dir="ltr">

```python
def longest_positive_run(numbers):
    def scan(i, current, best):
        if i == len(numbers):
            return best
        current = current + 1 if numbers[i] > 0 else 0
        return scan(i + 1, current, max(best, current))
    return scan(0, 0, 0)
```

</div>

---

## שאלה 2: מחרוזות ואימות כתובת

### דרך הפתרון

מפצלים את הכתובת לארבעה רכיבים.

בודקים שכל רכיב מכיל ספרות באנגלית בלבד, שאין אפסים מובילים ושערכו אינו עולה על 255.

### קוד הפתרון

<div dir="ltr">

```python
def is_valid_ipv4(address):
    parts = address.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        if not part or not part.isascii() or not part.isdigit():
            return False
        if len(part) > 3 or (len(part) > 1 and part[0] == "0"):
            return False
        if int(part) > 255:
            return False
    return True
```

</div>

---

## שאלה 3: מטריצות ורצפים ישרים

### דרך הפתרון

מתקדמים מהתא הנתון בכיוון המבוקש וסופרים כל תא שערכו זהה.

בסעיף השני בודקים את שני הכיוונים בכל תא מתאים, בסדר שנקבע בשאלה, ומעדכנים רק בשיפור ממש.

### קוד הפתרון

<div dir="ltr">

```python
def straight_run_length(matrix, row, col, direction):
    value = matrix[row][col]
    r, c = row, col
    length = 0
    while r < len(matrix) and c < len(matrix[r]) and matrix[r][c] == value:
        length += 1
        if direction == "right":
            c += 1
        else:
            r += 1
    return length


def longest_value_run(matrix, value):
    best = (-1, -1, "", 0)
    for r in range(len(matrix)):
        for c in range(len(matrix[r])):
            if matrix[r][c] == value:
                for direction in ("right", "down"):
                    length = straight_run_length(matrix, r, c, direction)
                    if length > best[3]:
                        best = (r, c, direction, length)
    return best
```

</div>

---

## שאלה 4: מבני נתונים וחישוב עלויות משלוח

### דרך הפתרון

מאתרים את החבילה ואת אזור המשלוח ומוודאים שהיא עומדת במגבלת המשקל.

בסיכום לפי לקוחות צוברים רק את מחירי החבילות התקינות, ואת מזהי החבילות שנדחו שומרים ברשימה נפרדת.

### קוד הפתרון

<div dir="ltr">

```python
def package_price(zones, packages, package_id):
    package = next((p for p in packages if p["id"] == package_id), None)
    if package is None:
        return -1
    zone = next(z for z in zones if z["id"] == package["zone_id"])
    weight = package["weight"]
    if weight > zone["max_weight"]:
        return -1
    return zone["base"] + (weight - 1) * zone["extra"]


def customer_shipping_summary(zones, packages):
    result = {}
    for package in packages:
        name = package["customer"]
        total, rejected = result.get(name, (0, []))
        price = package_price(zones, packages, package["id"])
        if price == -1:
            rejected.append(package["id"])
        else:
            total += price
        result[name] = (total, rejected)
    return result
```

</div>

---

## בדיקות הרצה

<div dir="ltr">

```python
def main():
    assert longest_positive_run([2, 5, 0, 3, 1, 7, -4, 6]) == 3
    assert longest_positive_run([1, 2, 3, 4]) == 4
    assert longest_positive_run([0, -2, -1]) == 0
    assert longest_positive_run([0, 5, 6]) == 2
    assert longest_positive_run([]) == 0
    assert is_valid_ipv4("192.168.1.1")
    assert is_valid_ipv4("0.0.0.0")
    assert is_valid_ipv4("255.255.255.255")
    assert not is_valid_ipv4("256.1.1.1")
    assert not is_valid_ipv4("192.168.01.1")
    assert not is_valid_ipv4("1..2.3")
    assert not is_valid_ipv4("1.2.3.-4")
    assert not is_valid_ipv4("")
    matrix = [[2, 2, 2, 0], [1, 2, 3, 2], [1, 2, 3, 2], [1, 0, 3, 2]]
    assert straight_run_length(matrix, 0, 0, "right") == 3
    assert straight_run_length(matrix, 0, 1, "down") == 3
    assert longest_value_run(matrix, 2) == (0, 0, "right", 3)
    assert longest_value_run(matrix, 1) == (1, 0, "down", 3)
    assert longest_value_run(matrix, 3) == (1, 2, "down", 3)
    assert longest_value_run([[7, 7], [7, 7]], 7) == (0, 0, "right", 2)
    assert longest_value_run([], 2) == (-1, -1, "", 0)
    zones = [{"id": i, "base": b, "extra": e, "max_weight": m} for i, b, e, m in [(1, 20, 4, 10), (2, 15, 3, 5), (3, 25, 5, 8)]]
    packages = [{"id": i, "customer": c, "zone_id": z, "weight": w} for i, c, z, w in [(101, "Dana", 1, 3), (102, "Dana", 2, 6), (103, "Avi", 2, 1), (104, "Avi", 3, 4), (105, "Dana", 1, 10)]]
    assert package_price(zones, packages, 101) == 28
    assert package_price(zones, packages, 102) == -1
    assert package_price(zones, packages, 105) == 56
    assert package_price(zones, packages, 999) == -1
    assert customer_shipping_summary(zones, packages) == {"Dana": (84, [102]), "Avi": (55, [])}
    assert customer_shipping_summary(zones, []) == {}
    assert customer_shipping_summary(zones, [{"id": 201, "customer": "Noa", "zone_id": 2, "weight": 9}]) == {"Noa": (0, [201])}
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_015.md) | [כל המבחנים](README.md)

</div>
