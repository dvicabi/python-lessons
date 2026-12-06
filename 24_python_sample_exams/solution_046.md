<div dir="rtl">

# פתרון מבחן דוגמה 046

[חזרה למבחן](exam_046.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה ברשימות מקוננות

### דרך הפתרון

רשימה ריקה תורמת אחת לספירה.

ברשימה שאינה ריקה מפעילים את הפונקציה רק על האיברים שהם רשימות ומחברים את התוצאות.

### קוד הפתרון

<div dir="ltr">

```python
def count_empty_lists(numbers):
    if not numbers:
        return 1
    total = 0
    for value in numbers:
        if isinstance(value, list):
            total += count_empty_lists(value)
    return total
```

</div>

---

## שאלה 2: מחרוזות והחלת תבנית אותיות

### דרך הפתרון

שומרים אינדקס נפרד לתבנית.

מקדמים אותו רק עבור אות באנגלית ומשתמשים בשארית חלוקה כדי לחזור לתחילת התבנית.

שאר התווים מועתקים ללא שינוי.

### קוד הפתרון

<div dir="ltr">

```python
def apply_case_pattern(text, pattern):
    result = []
    i = 0
    for char in text:
        if "a" <= char <= "z" or "A" <= char <= "Z":
            reference = pattern[i % len(pattern)]
            result.append(char.upper() if reference.isupper() else char.lower())
            i += 1
        else:
            result.append(char)
    return "".join(result)
```

</div>

---

## שאלה 3: מטריצות וטווח ראייה

### דרך הפתרון

מתקדמים בכיוון הנתון וסופרים כל תא קיים עד לקצה או עד לתא החוסם, כולל התא החוסם עצמו.

מסכמים לכל תא את ארבעת הכיוונים ושומרים את כל בעלי השיא.

### קוד הפתרון

<div dir="ltr">

```python
def visible_cells(heights, row, col, direction):
    dr, dc = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}[direction]
    height = heights[row][col]
    r, c = row + dr, col + dc
    count = 0
    blocked = False
    while 0 <= r < len(heights) and 0 <= c < len(heights[r]) and not blocked:
        count += 1
        blocked = heights[r][c] >= height
        r += dr
        c += dc
    return count


def best_view_positions(heights):
    best = -1
    result = []
    for r in range(len(heights)):
        for c in range(len(heights[r])):
            score = sum(visible_cells(heights, r, c, d) for d in "UDLR")
            if score > best:
                best = score
                result = [(r, c)]
            elif score == best:
                result.append((r, c))
    return result, max(0, best)
```

</div>

---

## שאלה 4: מבני נתונים וניתוח צפייה בתוכן

### דרך הפתרון

צוברים את זמן הצפייה של כל משתמש בסרטון ומסננים לפי מחצית ממשכו.

אוספים את מזהי הצופים הפעילים מכל סרטון לקבוצה של הקטגוריה המתאימה, כדי לא לספור אותו משתמש פעמיים.

### קוד הפתרון

<div dir="ltr">

```python
def active_video_viewers(videos, views, video_id):
    video = next((v for v in videos if v["id"] == video_id), None)
    if video is None:
        return []
    totals = {}
    for view in views:
        if view["video_id"] == video_id:
            i = view["user_id"]
            totals[i] = totals.get(i, 0) + view["seconds"]
    return [i for i in totals if 2 * totals[i] >= video["duration"]]


def category_viewer_counts(videos, views):
    groups = {}
    for video in videos:
        group = groups.setdefault(video["category"], set())
        group.update(active_video_viewers(videos, views, video["id"]))
    return {category: len(group) for category, group in groups.items()}
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן וכוללות בדיקת מצב הקלט כאשר נדרש עדכון במקום.

<div dir="ltr">

```python
def main():
    assert (count_empty_lists([1, [], [[], [2, []]]])) == (3), "count_empty_lists example 1"
    assert (count_empty_lists([[], []])) == (2), "count_empty_lists example 2"
    assert (count_empty_lists([[[]]])) == (1), "count_empty_lists example 3"
    assert (count_empty_lists([1, [2, [3]]])) == (0), "count_empty_lists example 4"
    assert (count_empty_lists([0])) == (0), "count_empty_lists example 5"
    assert (count_empty_lists([])) == (1), "count_empty_lists example 6"
    assert (apply_case_pattern("abcdef", "Aa")) == ("AbCdEf"), "apply_case_pattern example 7"
    assert (apply_case_pattern("Hello, World!", "aA")) == ("hElLo, WoRlD!"), "apply_case_pattern example 8"
    assert (apply_case_pattern("12ab-3cd", "ABc")) == ("12AB-3cD"), "apply_case_pattern example 9"
    assert (apply_case_pattern("test", "a")) == ("test"), "apply_case_pattern example 10"
    assert (apply_case_pattern("ABC", "Ab")) == ("AbC"), "apply_case_pattern example 11"
    assert (apply_case_pattern("123", "A")) == ("123"), "apply_case_pattern example 12"
    assert (apply_case_pattern("", "Ab")) == (""), "apply_case_pattern example 13"
    heights = [[3, 1, 4, 2], [2, 5, 2, 6], [1, 2, 3, 1]]
    assert (visible_cells(heights, 1, 1, "U")) == (1), "visible_cells example 14"
    assert (visible_cells(heights, 1, 1, "R")) == (2), "visible_cells example 15"
    assert (visible_cells(heights, 1, 1, "D")) == (1), "visible_cells example 16"
    assert (visible_cells(heights, 0, 0, "R")) == (2), "visible_cells example 17"
    assert (visible_cells(heights, 0, 0, "U")) == (0), "visible_cells example 18"
    assert (visible_cells(heights, 2, 2, "U")) == (2), "visible_cells example 19"
    assert (best_view_positions([[3, 1, 4, 2], [2, 5, 2, 6], [1, 2, 3, 1]])) == (([(0, 2), (1, 1), (1, 3), (2, 2)], 5)), "best_view_positions example 20"
    assert (best_view_positions([[1, 1], [1, 1]])) == (([(0, 0), (0, 1), (1, 0), (1, 1)], 2)), "best_view_positions example 21"
    assert (best_view_positions([[7]])) == (([(0, 0)], 0)), "best_view_positions example 22"
    assert (best_view_positions([[1, 2, 3, 4]])) == (([(0, 2), (0, 3)], 3)), "best_view_positions example 23"
    assert (best_view_positions([])) == (([], 0)), "best_view_positions example 24"
    assert (best_view_positions([[], []])) == (([], 0)), "best_view_positions example 25"
    videos = [ {"id": 1, "title": "Loops", "category": "Python", "duration": 100}, {"id": 2, "title": "Lists", "category": "Python", "duration": 80}, {"id": 3, "title": "Queries", "category": "SQL", "duration": 120}, {"id": 4, "title": "Joins", "category": "SQL", "duration": 60} ]
    views = [ {"video_id": 1, "user_id": 11, "seconds": 40}, {"video_id": 1, "user_id": 11, "seconds": 20}, {"video_id": 1, "user_id": 12, "seconds": 50}, {"video_id": 2, "user_id": 11, "seconds": 40}, {"video_id": 2, "user_id": 13, "seconds": 39}, {"video_id": 3, "user_id": 12, "seconds": 60}, {"video_id": 3, "user_id": 13, "seconds": 30}, {"video_id": 3, "user_id": 13, "seconds": 40} ]
    assert (active_video_viewers(videos, views, 1)) == ([11, 12]), "active_video_viewers example 26"
    assert (active_video_viewers(videos, views, 2)) == ([11]), "active_video_viewers example 27"
    assert (active_video_viewers(videos, views, 3)) == ([12, 13]), "active_video_viewers example 28"
    assert (active_video_viewers(videos, views, 4)) == ([]), "active_video_viewers example 29"
    assert (active_video_viewers(videos, views, 9)) == ([]), "active_video_viewers example 30"
    assert (category_viewer_counts(videos, views)) == ({"Python": 2, "SQL": 2}), "category_viewer_counts example 31"
    assert (category_viewer_counts(videos, [])) == ({"Python": 0, "SQL": 0}), "category_viewer_counts example 32"
    assert (category_viewer_counts([], [])) == ({}), "category_viewer_counts example 33"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_046.md) | [כל המבחנים](README.md)

</div>
