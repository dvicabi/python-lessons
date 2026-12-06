<div dir="rtl">

# פתרון מבחן דוגמה 004

[חזרה למבחן](exam_004.md) | [כל המבחנים](README.md)

---

מומלץ לנסות לפתור כל שאלה באופן עצמאי לפני צפייה בפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

בכל קריאה בודקים איבר אחד ומוסיפים 1 רק כאשר הוא שווה למספר המבוקש.

תנאי העצירה הוא סיום הרשימה.

### קוד הפתרון

<div dir="ltr">

```python
def number_of_instances(number_list, num):
    def count(index):
        if index == len(number_list):
            return 0
        return int(number_list[index] == num) + count(index + 1)

    return count(0)
```

</div>

---

## שאלה 2: מחרוזות

### דרך הפתרון

סורקים את הטקסט שורה אחר שורה ושומרים מצב המציין אם נמצאים בתוך בלוק הערות.

מחוץ לבלוק מסירים הערה שמתחילה בסולמית מחוץ למחרוזת, ממירים תוכן בגרשיים כפולים לאותיות גדולות ומוסיפים הזחה.

שורות ריקות נשמרות ריקות; בשורות קוד מוסרים רווחים חיצוניים לפני הוספת ארבעה רווחים.

### קוד הפתרון

<div dir="ltr">

```python
def format_code_blocks(text):
    result = []
    in_block = False
    for line in text.split("\n"):
        if in_block:
            result.append(line)
            if line.strip() == "'''":
                in_block = False
        elif line.startswith("'''"):
            result.append(line)
            in_block = True
        elif line.strip() == "":
            result.append("")
        else:
            code = ""
            quote = None
            escaped = False
            i = 0
            while i < len(line):
                char = line[i]
                if quote is None and char == "#":
                    i = len(line)
                else:
                    if escaped:
                        code += char.upper() if quote == '"' else char
                        escaped = False
                    elif quote is not None and char == "\\":
                        code += char
                        escaped = True
                    elif char == quote:
                        code += char
                        quote = None
                    elif quote is None and char in ("'", '"'):
                        quote = char
                        code += char
                    else:
                        code += char.upper() if quote == '"' else char
                    i += 1
            result.append("    " + code.strip())
    return "\n".join(result)
```

</div>

---

## שאלה 3: מטריצות

### דרך הפתרון

סעיף א סוכם רק את התאים הנמצאים בין הקואורדינטות, ללא הקצוות.

בסעיף ב מאתרים אפסים בזוגות עוקבים ומזמנים את סעיף א לכל זוג, כך שכל אפס משמש פעם אחת לכל היותר.

### קוד הפתרון

<div dir="ltr">

```python
def get_sum_bounded_segment(the_lists, start_row, start_col, end_row, end_col):
    total = 0
    start = (start_row, start_col)
    end = (end_row, end_col)
    for r in range(start_row, end_row + 1):
        for c in range(len(the_lists[r])):
            if start < (r, c) < end:
                total += the_lists[r][c]
    return total


def sum_all_bounded_segments(the_lists):
    start = None
    total = 0
    for r in range(len(the_lists)):
        for c in range(len(the_lists[r])):
            if the_lists[r][c] == 0:
                if start is None:
                    start = (r, c)
                else:
                    total += get_sum_bounded_segment(
                        the_lists, start[0], start[1], r, c
                    )
                    start = None
    return total
```

</div>

---

## שאלה 4: מבני נתונים

### דרך הפתרון

ממפים את מזהי המנות לרשומות שלהן ומחשבים לכל מסעדה ממוצע או ספירה לפי קטגוריה.

במסעדות ללא מנות אין ממוצע מוגדר, ולכן הן אינן מועמדות לבחירה; אם אין מסעדה מתאימה מוחזר None.

מניחים שמזהי המנות בתפריטים קיימים במאגר.

### קוד הפתרון

<div dir="ltr">

```python
def most_expensive_resturant(resturants, dishes):
    prices = {d["dish_id"]: d["price"] for d in dishes}
    best_name = None
    best_avg = None
    for resturant in resturants:
        menu = resturant["menu"]
        if menu:
            avg = sum(prices[i] for i in menu) / len(menu)
            if best_avg is None or avg > best_avg:
                best_avg = avg
                best_name = resturant["name"]
    return best_name


def how_many_dishes_from_category(resturants, dishes, category):
    categories = {d["dish_id"]: d["category"] for d in dishes}
    result = {}
    for resturant in resturants:
        count = 0
        for dish_id in resturant["menu"]:
            if categories[dish_id] == category:
                count += 1
        result[resturant["name"]] = count
    return result
```

</div>

---

## בדיקות הרצה

העתיקו את כל פונקציות הפתרון לקובץ אחד והוסיפו את הפונקציה הבאה.

<div dir="ltr">

```python
def main():
    assert number_of_instances([2, 7, 4, 2, 8, 9, 2, 3, 1], 2) == 3
    assert number_of_instances([], 2) == 0
    assert number_of_instances([2, 7, 4], 5) == 0
    assert number_of_instances([-1, -1, 0], -1) == 2
    text = "'''\nThis is a comment block\nMultiple lines\n'''\nx = \"hello\" # this is a comment\ny = 'world'\nprint(x + \" \" + y)\n'''\nAnother comment block\n'''\nz = \"python\"\n"
    expected = "'''\nThis is a comment block\nMultiple lines\n'''\n    x = \"HELLO\"\n    y = 'world'\n    print(x + \" \" + y)\n'''\nAnother comment block\n'''\n    z = \"PYTHON\"\n"
    assert format_code_blocks(text) == expected
    assert format_code_blocks("'hello' you! \"I love you\" ") == "    'hello' you! \"I LOVE YOU\""
    assert format_code_blocks('x = "a#b" # outside') == '    x = "A#B"'
    assert format_code_blocks("") == ""
    matrix = [[1, 2, 0], [3, 0, 3, 5, 2], [1, 3, 0, 0]]
    assert get_sum_bounded_segment(matrix, 0, 2, 1, 1) == 3
    assert get_sum_bounded_segment(matrix, 1, 2, 2, 2) == 11
    assert get_sum_bounded_segment(matrix, 2, 2, 2, 3) == 0
    assert sum_all_bounded_segments(matrix) == 3
    assert sum_all_bounded_segments([[0, -3, 0, 0, 7, 0]]) == 4
    assert sum_all_bounded_segments([[0, 2]]) == 0
    assert sum_all_bounded_segments([]) == 0
    dishes = [{"dish_id": 101, "price": 45, "category": "starter"}, {"dish_id": 102, "price": 75, "category": "main"}, {"dish_id": 103, "price": 35, "category": "dessert"}, {"dish_id": 104, "price": 27, "category": "dessert"}]
    restaurants = [{"name": "Downtown Kitchen", "menu": [101, 102, 104]}, {"name": "Port Restaurant", "menu": [102, 103]}, {"name": "Beach Bistro", "menu": [101, 102, 103, 104]}]
    assert most_expensive_resturant(restaurants, dishes) == "Port Restaurant"
    assert how_many_dishes_from_category(restaurants, dishes, "dessert") == {"Downtown Kitchen": 1, "Port Restaurant": 1, "Beach Bistro": 2}
    assert how_many_dishes_from_category(restaurants, dishes, "starter") == {"Downtown Kitchen": 1, "Port Restaurant": 0, "Beach Bistro": 1}
    assert most_expensive_resturant([], dishes) is None
    assert most_expensive_resturant([{"name": "First", "menu": [101]}, {"name": "Second", "menu": [101]}], dishes) == "First"
```

</div>

הפעילו את הפונקציה מתוך סביבת ההרצה או בעזרת כלי הבדיקות של המאגר.

[חזרה למבחן](exam_004.md) | [כל המבחנים](README.md)

</div>
