<div dir="rtl">

# פתרון מבחן דוגמה 002

[חזרה למבחן](exam_002.md) | [כל המבחנים](README.md)

---

מומלץ לנסות לפתור כל שאלה באופן עצמאי לפני צפייה בפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

שומרים את הרשימה המקורית ומקדמים אינדקס בכל קריאה רקורסיבית.

כל זוג סמוך שווה מוסיף 1 לסכום.

### קוד הפתרון

<div dir="ltr">

```python
def twin_neighbours(my_list):
    def count(i):
        if i + 1 >= len(my_list):
            return 0
        return int(my_list[i] == my_list[i + 1]) + count(i + 1)

    return count(0)
```

</div>

---

## שאלה 2: מטריצות

### דרך הפתרון

משחלפים את התאים מעל האלכסון עם התאים המתאימים מתחתיו.

לאחר מכן הופכים כל שורה באמצעות החלפות במקום, ללא רשימת עזר.

### קוד הפתרון

<div dir="ltr">

```python
def rotate_matrix_90_degrees_clockwise(matrix):
    n = len(matrix)
    for r in range(n):
        for c in range(r + 1, n):
            matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
    for r in range(n):
        for c in range(n // 2):
            other = n - 1 - c
            matrix[r][c], matrix[r][other] = matrix[r][other], matrix[r][c]
```

</div>

---

## שאלה 3: מרחק מינימלי ברשימה

### דרך הפתרון

מאתרים את האינדקס הראשון והאחרון של כל ערך ומחשבים את סכום מרחקיו מהקצוות.

במקרה של שוויון בסעיף השני שומרים את הערך הראשון.

עבור רשימה ריקה, שלא הוגדרה בשאלה, מוחזר None.

### קוד הפתרון

<div dir="ltr">

```python
def distance_of_number_in_list(lst, num):
    first = -1
    last = -1
    for i in range(len(lst)):
        if lst[i] == num:
            if first == -1:
                first = i
            last = i
    if first == -1:
        return -1
    return first + len(lst) - 1 - last


def find_minimal_distance_number(the_list):
    best = None
    best_distance = None
    seen = set()
    for value in the_list:
        if value not in seen:
            seen.add(value)
            distance = distance_of_number_in_list(the_list, value)
            if best_distance is None or distance < best_distance:
                best = value
                best_distance = distance
    return best
```

</div>

---

## שאלה 4: מחרוזות

### דרך הפתרון

מפרידים מילים לפי רווחים ומפעילים את פעולת ההמרה על כל מילה בנפרד.

הפונקציה capitalize מטפלת גם במילים המתחילות בספרה או בסימן.

### קוד הפתרון

<div dir="ltr">

```python
def capitalize_words(str):
    words = str.split()
    result = []
    for word in words:
        result.append(word.capitalize())
    return " ".join(result)
```

</div>

---

## בדיקות הרצה

העתיקו את כל פונקציות הפתרון לקובץ אחד והוסיפו את הפונקציה הבאה.

<div dir="ltr">

```python
def main():
    assert twin_neighbours([1, 1, 1, 1, 1]) == 4
    assert twin_neighbours([1, 2, 1]) == 0
    assert twin_neighbours([]) == 0
    assert twin_neighbours([4]) == 0
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    original_id = id(matrix)
    rotate_matrix_90_degrees_clockwise(matrix)
    assert matrix == [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
    assert id(matrix) == original_id
    rotate_matrix_90_degrees_clockwise(matrix)
    assert matrix == [[9, 8, 7], [6, 5, 4], [3, 2, 1]]
    one = [[7]]
    rotate_matrix_90_degrees_clockwise(one)
    assert one == [[7]]
    nums = [4, 10, 13, 71, 10, 10, 71, 71, 2, 10]
    assert distance_of_number_in_list(nums, 71) == 5
    assert distance_of_number_in_list(nums, 13) == 9
    assert distance_of_number_in_list(nums, 99) == -1
    assert find_minimal_distance_number(nums) == 10
    assert find_minimal_distance_number([5, 6]) == 5
    assert find_minimal_distance_number([]) is None
    assert capitalize_words("welcome to my blog") == "Welcome To My Blog"
    assert capitalize_words(" this 2Nd OPTION wITh feW SPACES and $#COMBOs") == "This 2nd Option With Few Spaces And $#combos"
    assert capitalize_words("   ") == ""
```

</div>

הפעילו את הפונקציה מתוך סביבת ההרצה או בעזרת כלי הבדיקות של המאגר.

[חזרה למבחן](exam_002.md) | [כל המבחנים](README.md)

</div>
