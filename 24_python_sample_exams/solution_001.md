<div dir="rtl">

# פתרון מבחן דוגמה 001

[חזרה למבחן](exam_001.md) | [כל המבחנים](README.md)

---

מומלץ לנסות לפתור כל שאלה באופן עצמאי לפני צפייה בפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

מחשבים את ספרות העשרות והיחידות פעם אחת ובודקים רקורסיבית כל זוג סמוך.

תנאי העצירה הוא כאשר אין עוד זוג לבדיקה.

### קוד הפתרון

<div dir="ltr">

```python
def count_tens_units(num_list, num):
    tens = num // 10
    units = num % 10

    def count(index):
        if index + 1 >= len(num_list):
            return 0
        matches = 0
        if num_list[index] == tens and num_list[index + 1] == units:
            matches = 1
        return matches + count(index + 1)

    return count(0)
```

</div>

---

## שאלה 2: רשימות דו ממדיות

### דרך הפתרון

בודקים תחילה את ספרת העשרות ואת גבולות המטריצה.

לאחר מכן בודקים את שמונת הכיוונים ומפעילים את פונקציית העזר על כל תא בסריקה.

### קוד הפתרון

<div dir="ltr">

```python
def is_number_exist(the_list, row, col, num):
    if not (0 <= row < len(the_list)):
        return False
    if not (0 <= col < len(the_list[row])):
        return False
    if the_list[row][col] != num // 10:
        return False

    found = False
    for dr in range(-1, 2):
        for dc in range(-1, 2):
            if dr != 0 or dc != 0:
                r = row + dr
                c = col + dc
                if 0 <= r < len(the_list):
                    if 0 <= c < len(the_list[r]):
                        if the_list[r][c] == num % 10:
                            found = True
    return found


def where_number_in_2dim_list(the_2dim_list, num):
    result = []
    for r in range(len(the_2dim_list)):
        for c in range(len(the_2dim_list[r])):
            if is_number_exist(the_2dim_list, r, c, num):
                result.append([r, c])
    return result
```

</div>

---

## שאלה 3: ממוצעי שכנים

### דרך הפתרון

מחשבים חצי מרוחב החלון ובודקים תחילה אם החלון נמצא במלואו ברשימה.

בונים רשימת תוצאות חדשה בלי לשנות את הקלט.

### קוד הפתרון

<div dir="ltr">

```python
def neighbors_avg(num_list, num_neighbors, at_index):
    half = num_neighbors // 2
    start = at_index - half
    end = at_index + half
    if start < 0 or end >= len(num_list):
        return num_list[at_index]
    total = 0
    for i in range(start, end + 1):
        total += num_list[i]
    return total / num_neighbors


def create_avg_neighbors(num_list, num_neighbors):
    result = []
    for i in range(len(num_list)):
        result.append(neighbors_avg(num_list, num_neighbors, i))
    return result
```

</div>

---

## שאלה 4: מחרוזות

### דרך הפתרון

משתמשים בחיפוש המובנה החל מכל מופע שנמצא ומתקדמים בתו אחד בלבד כדי לספור גם מופעים חופפים.

במקרה של מחרוזת חיפוש ריקה, שלא הוגדר בשאלה, נבחר להחזיר 0.

### קוד הפתרון

<div dir="ltr">

```python
def count_substring(text, mini_text):
    if mini_text == "":
        return 0
    total = 0
    for word in text:
        index = word.find(mini_text)
        while index != -1:
            total += 1
            index = word.find(mini_text, index + 1)
    return total
```

</div>

---

## בדיקות הרצה

העתיקו את כל פונקציות הפתרון לקובץ אחד והוסיפו את הפונקציה הבאה.

<div dir="ltr">

```python
def main():
    assert count_tens_units([4, 2, 4, 2, 4], 42) == 2
    assert count_tens_units([1, 1, 1], 11) == 2
    assert count_tens_units([], 42) == 0
    assert count_tens_units([2, 4], 42) == 0
    matrix = [[5, 8, 3, 2, 1, 3], [2, 4, 3, 8, 7, 2],
              [4, 9, 7, 7, 4, 8], [1, 3, 8, 3, 9, 6]]
    assert is_number_exist(matrix, 3, 3, 34)
    assert not is_number_exist(matrix, 0, 5, 34)
    assert not is_number_exist([[3]], 0, 0, 33)
    assert where_number_in_2dim_list(matrix, 34) == [[0, 2], [1, 2], [3, 1], [3, 3]]
    assert where_number_in_2dim_list(matrix, 67) == []
    assert where_number_in_2dim_list([[4, 3, 4]], 34) == [[0, 1]]
    assert where_number_in_2dim_list([], 34) == []
    nums = [-10, -1, 8, 5, 1, 3, 8, 10, 12, 3]
    assert neighbors_avg(nums, 3, 6) == 7
    assert neighbors_avg(nums, 5, 4) == 5
    assert neighbors_avg(nums, 3, 0) == -10
    assert neighbors_avg(nums, 7, 7) == 10
    assert create_avg_neighbors(nums, 5) == [-10, -1, 0.6, 3.2, 5, 5.4, 6.8, 7.2, 12, 3]
    assert create_avg_neighbors([], 3) == []
    assert count_substring(["abcdbcabc"], "bc") == 3
    assert count_substring(["aaaa", "abc"], "aa") == 3
    assert count_substring(["bcc", "ccb", "abccba"], "bccb") == 1
    assert count_substring([], "a") == 0
    assert count_substring(["a"], "") == 0
```

</div>

הפעילו את הפונקציה מתוך סביבת ההרצה או בעזרת כלי הבדיקות של המאגר.

[חזרה למבחן](exam_001.md) | [כל המבחנים](README.md)

</div>
