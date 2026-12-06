<div dir="rtl">

# פתרון מבחן דוגמה 047

[חזרה למבחן](exam_047.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה וזוגיות מתחלפת

### דרך הפתרון

משווים את שאריות החלוקה ב־2 של כל זוג סמוך.

שוויון בין השאריות מציין כישלון, וסיום כל הזוגות ללא כישלון מציין הצלחה.

### קוד הפתרון

<div dir="ltr">

```python
def has_alternating_parity(numbers):
    def scan(i):
        if i + 1 >= len(numbers):
            return True
        return numbers[i] % 2 != numbers[i + 1] % 2 and scan(i + 1)
    return scan(0)
```

</div>

---

## שאלה 2: מחרוזות והתאמת תבנית מילים

### דרך הפתרון

בונים שני מילונים המקשרים אות למילה ומילה לאות.

בכל זוג בודקים ששתי ההתאמות אינן סותרות מיפוי קודם.

כך מובטח שגם אותיות שונות אינן מייצגות אותה מילה.

### קוד הפתרון

<div dir="ltr">

```python
def matches_word_pattern(pattern, text):
    words = text.lower().split()
    if len(pattern) != len(words):
        return False
    by_letter = {}
    by_word = {}
    for letter, word in zip(pattern, words):
        if letter in by_letter and by_letter[letter] != word:
            return False
        if word in by_word and by_word[word] != letter:
            return False
        by_letter[letter] = word
        by_word[word] = letter
    return True
```

</div>

---

## שאלה 3: רשימות והסרת רצפים

### דרך הפתרון

קוראים כל רצף מקורי בשלמותו לפני שינוי הנתונים.

משתמשים באינדקס קריאה ואינדקס כתיבה כדי לדחוס את האיברים שנשארו לתחילת אותה רשימה.

מאחר שהכתיבה אינה מתקדמת מעבר לקריאה, ערכים עתידיים אינם משתנים לפני בדיקתם.

### קוד הפתרון

<div dir="ltr">

```python
def equal_run_end(numbers, start):
    end = start
    while end + 1 < len(numbers) and numbers[end + 1] == numbers[start]:
        end += 1
    return end


def remove_long_runs(numbers, minimum_length):
    read = write = 0
    original_length = len(numbers)
    while read < original_length:
        end = equal_run_end(numbers, read)
        if end - read + 1 < minimum_length:
            for i in range(read, end + 1):
                numbers[write] = numbers[i]
                write += 1
        read = end + 1
    del numbers[write:]
    return original_length - write
```

</div>

---

## שאלה 4: מבני נתונים וסינון תפריטים

### דרך הפתרון

מאתרים את המנה ומאחדים את התגיות של מרכיביה.

מחזירים את התגיות האסורות שנמצאו בסדר הרשימה שהתקבלה וללא כפילויות.

מסננים את המנות לפי מחיר והיעדר תגיות אסורות.

### קוד הפתרון

<div dir="ltr">

```python
def dish_conflicts(ingredients, dishes, dish_id, forbidden_tags):
    dish = next((d for d in dishes if d["id"] == dish_id), None)
    if dish is None:
        return None
    catalog = {i["id"]: i["tags"] for i in ingredients}
    tags = set()
    for i in dish["ingredients"]:
        tags.update(catalog[i])
    return [tag for tag in dict.fromkeys(forbidden_tags) if tag in tags]


def filtered_menu(ingredients, dishes, forbidden_tags, max_price):
    names = []
    total = 0
    for dish in dishes:
        if dish["price"] <= max_price:
            if not dish_conflicts(ingredients, dishes, dish["id"], forbidden_tags):
                names.append(dish["name"])
                total += dish["price"]
    return names, total
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן וכוללות בדיקת מצב הקלט כאשר נדרש עדכון במקום.

<div dir="ltr">

```python
def main():
    assert (has_alternating_parity([2, 3, 4, 7, 0])) == (True), "has_alternating_parity example 1"
    assert (has_alternating_parity([-3, -2, 5, -4])) == (True), "has_alternating_parity example 2"
    assert (has_alternating_parity([1, 3, 2])) == (False), "has_alternating_parity example 3"
    assert (has_alternating_parity([0, 2])) == (False), "has_alternating_parity example 4"
    assert (has_alternating_parity([7])) == (True), "has_alternating_parity example 5"
    assert (has_alternating_parity([])) == (True), "has_alternating_parity example 6"
    assert (matches_word_pattern("abba", "dog cat CAT Dog")) == (True), "matches_word_pattern example 7"
    assert (matches_word_pattern("abba", "dog cat cat fish")) == (False), "matches_word_pattern example 8"
    assert (matches_word_pattern("ab", "same same")) == (False), "matches_word_pattern example 9"
    assert (matches_word_pattern("aaa", "red RED red")) == (True), "matches_word_pattern example 10"
    assert (matches_word_pattern("abc", "one two")) == (False), "matches_word_pattern example 11"
    assert (matches_word_pattern("", "   ")) == (True), "matches_word_pattern example 12"
    assert (matches_word_pattern("a", "")) == (False), "matches_word_pattern example 13"
    numbers = [4, 4, 1, 3, 3, 3, 1, 8, 8]
    assert (equal_run_end(numbers, 0)) == (1), "equal_run_end example 14"
    assert (equal_run_end(numbers, 1)) == (1), "equal_run_end example 15"
    assert (equal_run_end(numbers, 2)) == (2), "equal_run_end example 16"
    assert (equal_run_end(numbers, 3)) == (5), "equal_run_end example 17"
    assert (equal_run_end(numbers, 5)) == (5), "equal_run_end example 18"
    assert (equal_run_end(numbers, 6)) == (6), "equal_run_end example 19"
    assert (equal_run_end(numbers, 7)) == (8), "equal_run_end example 20"
    assert (equal_run_end(numbers, 8)) == (8), "equal_run_end example 21"
    numbers = [4, 4, 1, 3, 3, 3, 1, 8, 8]
    assert (remove_long_runs(numbers, 2)) == (7), "remove_long_runs example 22"
    assert (numbers) == ([1, 1]), "remove_long_runs state example 23"
    numbers = [1, 1, 2, 2, 2, 1, 1]
    assert (remove_long_runs(numbers, 3)) == (3), "remove_long_runs example 24"
    assert (numbers) == ([1, 1, 1, 1]), "remove_long_runs state example 25"
    numbers = [5, 5, 5]
    assert (remove_long_runs(numbers, 4)) == (0), "remove_long_runs example 26"
    assert (numbers) == ([5, 5, 5]), "remove_long_runs state example 27"
    numbers = [0, -2, 0]
    assert (remove_long_runs(numbers, 1)) == (3), "remove_long_runs example 28"
    assert (numbers) == ([]), "remove_long_runs state example 29"
    numbers = []
    assert (remove_long_runs(numbers, 2)) == (0), "remove_long_runs example 30"
    assert (numbers) == ([]), "remove_long_runs state example 31"
    ingredients = [ {"id": 1, "name": "Bread", "tags": ["gluten"]}, {"id": 2, "name": "Cheese", "tags": ["milk"]}, {"id": 3, "name": "Tomato", "tags": []}, {"id": 4, "name": "Pesto", "tags": ["nuts", "milk"]} ]
    dishes = [ {"id": 11, "name": "Toast", "ingredients": [1, 2], "price": 20}, {"id": 12, "name": "Salad", "ingredients": [3], "price": 18}, {"id": 13, "name": "Pasta", "ingredients": [1, 3, 4], "price": 30}, {"id": 14, "name": "Plate", "ingredients": [2, 3], "price": 18} ]
    assert (dish_conflicts(ingredients, dishes, 11, ["milk"])) == (["milk"]), "dish_conflicts example 32"
    assert (dish_conflicts(ingredients, dishes, 13, ["nuts", "milk", "nuts"])) == (["nuts", "milk"]), "dish_conflicts example 33"
    assert (dish_conflicts(ingredients, dishes, 12, ["gluten", "milk"])) == ([]), "dish_conflicts example 34"
    assert (dish_conflicts(ingredients, dishes, 99, ["milk"])) == (None), "dish_conflicts example 35"
    assert (filtered_menu(ingredients, dishes, ["milk"], 30)) == ((["Salad"], 18)), "filtered_menu example 36"
    assert (filtered_menu(ingredients, dishes, ["gluten"], 20)) == ((["Salad", "Plate"], 36)), "filtered_menu example 37"
    assert (filtered_menu(ingredients, dishes, [], 18)) == ((["Salad", "Plate"], 36)), "filtered_menu example 38"
    assert (filtered_menu(ingredients, dishes, ["milk", "gluten"], 10)) == (([], 0)), "filtered_menu example 39"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_047.md) | [כל המבחנים](README.md)

</div>
