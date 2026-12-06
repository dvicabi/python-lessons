<div dir="rtl">

# פתרון מבחן דוגמה 048

[חזרה למבחן](exam_048.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה וספירת אפשרויות

### דרך הפתרון

בכל קריאה בוחנים שתי אפשרויות: בחירת האיבר הנוכחי או דילוג עליו.

רק לאחר סיום הרשימה בודקים אם היעד שנותר הוא אפס, כדי לכלול גם אפסים ומספרים שליליים.

### קוד הפתרון

<div dir="ltr">

```python
def count_target_subsets(numbers, target):
    def count(i, remaining):
        if i == len(numbers):
            return int(remaining == 0)
        return count(i + 1, remaining - numbers[i]) + count(i + 1, remaining)
    return count(0, target)
```

</div>

---

## שאלה 2: מחרוזות ומיון מילים

### דרך הפתרון

מזהים את המילים לפי רצפים של אותיות באנגלית.

ממיינים בעזרת מפתח המייצג את מספר התנועות בסדר יורד.

המיון היציב שומר על סדר ההופעה המקורי בשוויון.

### קוד הפתרון

<div dir="ltr">

```python
def sort_words_by_vowels(text):
    words = []
    word = ""
    for char in text + " ":
        if "a" <= char <= "z" or "A" <= char <= "Z":
            word += char
        elif word:
            words.append(word)
            word = ""
    return sorted(words, key=lambda w: -sum(c.lower() in "aeiou" for c in w))
```

</div>

---

## שאלה 3: רשימות וחיתוך טווחים

### דרך הפתרון

חיתוך של שני טווחים מתחיל במקסימום של ההתחלות ומסתיים במינימום של הסיומים.

בסריקת שתי הרשימות מקדמים את הטווח שמסתיים קודם, משום שלא ייתכנו לו חיתוכים נוספים מול הטווחים הבאים ברשימה האחרת.

כך מתקבלת סריקה ליניארית.

### קוד הפתרון

<div dir="ltr">

```python
def interval_intersection(first_interval, second_interval):
    start = max(first_interval[0], second_interval[0])
    end = min(first_interval[1], second_interval[1])
    if start > end:
        return None
    return [start, end]


def intersect_interval_lists(first, second):
    i = j = 0
    result = []
    while i < len(first) and j < len(second):
        overlap = interval_intersection(first[i], second[j])
        if overlap is not None:
            result.append(overlap)
        a, b = first[i][1], second[j][1]
        if a <= b:
            i += 1
        if b <= a:
            j += 1
    return result
```

</div>

---

## שאלה 4: מבני נתונים והמרת הוצאות

### דרך הפתרון

מאתרים את שער המטבע ומכפילים בו את סכום ההוצאה.

בדוח מפרידים בין הוצאות שהומרו לבין הוצאות שאין להן שער.

בודקים במפורש None כדי שסכום אפס ייחשב המרה תקינה.

### קוד הפתרון

<div dir="ltr">

```python
def convert_expense(rates, expense):
    for rate in rates:
        if rate["currency"] == expense["currency"]:
            return expense["amount"] * rate["units_per_coin"]
    return None


def expense_category_report(rates, expenses):
    totals = {}
    rejected = []
    for expense in expenses:
        amount = convert_expense(rates, expense)
        if amount is None:
            rejected.append(expense["id"])
        else:
            category = expense["category"]
            totals[category] = totals.get(category, 0) + amount
    return totals, rejected
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן וכוללות בדיקת מצב הקלט כאשר נדרש עדכון במקום.

<div dir="ltr">

```python
def main():
    assert (count_target_subsets([1, 2, 3], 3)) == (2), "count_target_subsets example 1"
    assert (count_target_subsets([2, 2, 2], 4)) == (3), "count_target_subsets example 2"
    assert (count_target_subsets([0, 0], 0)) == (4), "count_target_subsets example 3"
    assert (count_target_subsets([1, -1, 2], 0)) == (2), "count_target_subsets example 4"
    assert (count_target_subsets([5, 6], 2)) == (0), "count_target_subsets example 5"
    assert (count_target_subsets([], 0)) == (1), "count_target_subsets example 6"
    assert (count_target_subsets([], 1)) == (0), "count_target_subsets example 7"
    assert (sort_words_by_vowels("sky, Audio! book code")) == (["Audio", "book", "code", "sky"]), "sort_words_by_vowels example 8"
    assert (sort_words_by_vowels("A1bc__Zoo")) == (["Zoo", "A", "bc"]), "sort_words_by_vowels example 9"
    assert (sort_words_by_vowels("cat DOG cat")) == (["cat", "DOG", "cat"]), "sort_words_by_vowels example 10"
    assert (sort_words_by_vowels("rhythm brr")) == (["rhythm", "brr"]), "sort_words_by_vowels example 11"
    assert (sort_words_by_vowels("123 --")) == ([]), "sort_words_by_vowels example 12"
    assert (sort_words_by_vowels("")) == ([]), "sort_words_by_vowels example 13"
    first = [[1, 5], [8, 10], [13, 17]]
    second = [[3, 8], [9, 12], [16, 20]]
    assert (interval_intersection([1, 5], [3, 8])) == ([3, 5]), "interval_intersection example 14"
    assert (interval_intersection([1, 5], [5, 9])) == ([5, 5]), "interval_intersection example 15"
    assert (interval_intersection([2, 8], [3, 4])) == ([3, 4]), "interval_intersection example 16"
    assert (interval_intersection([1, 2], [3, 5])) == (None), "interval_intersection example 17"
    assert (interval_intersection([-5, -1], [-3, 2])) == ([-3, -1]), "interval_intersection example 18"
    assert (intersect_interval_lists([[1, 5], [8, 10], [13, 17]], [[3, 8], [9, 12], [16, 20]])) == ([[3, 5], [8, 8], [9, 10], [16, 17]]), "intersect_interval_lists example 19"
    assert (intersect_interval_lists([[1, 10]], [[2, 3], [5, 6], [9, 11]])) == ([[2, 3], [5, 6], [9, 10]]), "intersect_interval_lists example 20"
    assert (intersect_interval_lists([[1, 2]], [[3, 4]])) == ([]), "intersect_interval_lists example 21"
    assert (intersect_interval_lists([[1, 2]], [[2, 3]])) == ([[2, 2]]), "intersect_interval_lists example 22"
    assert (intersect_interval_lists([], [[1, 5]])) == ([]), "intersect_interval_lists example 23"
    assert (intersect_interval_lists([], [])) == ([]), "intersect_interval_lists example 24"
    rates = [ {"currency": "X", "units_per_coin": 3}, {"currency": "Y", "units_per_coin": 5}, {"currency": "BASE", "units_per_coin": 1} ]
    expenses = [ {"id": 101, "category": "Travel", "currency": "X", "amount": 20}, {"id": 102, "category": "Food", "currency": "Y", "amount": 6}, {"id": 103, "category": "Travel", "currency": "BASE", "amount": 10}, {"id": 104, "category": "Food", "currency": "Z", "amount": 40}, {"id": 105, "category": "Office", "currency": "Y", "amount": 4}, {"id": 106, "category": "Food", "currency": "BASE", "amount": 0} ]
    assert (convert_expense(rates, expenses[0])) == (60), "convert_expense example 25"
    assert (convert_expense(rates, expenses[1])) == (30), "convert_expense example 26"
    assert (convert_expense(rates, expenses[2])) == (10), "convert_expense example 27"
    assert (convert_expense(rates, expenses[3])) == (None), "convert_expense example 28"
    assert (convert_expense(rates, expenses[4])) == (20), "convert_expense example 29"
    assert (convert_expense(rates, expenses[5])) == (0), "convert_expense example 30"
    assert (expense_category_report(rates, expenses)) == (({"Travel": 70, "Food": 30, "Office": 20}, [104])), "expense_category_report example 31"
    assert (expense_category_report(rates, [expenses[3]])) == (({}, [104])), "expense_category_report example 32"
    assert (expense_category_report(rates, [expenses[5]])) == (({"Food": 0}, [])), "expense_category_report example 33"
    assert (expense_category_report(rates, [])) == (({}, [])), "expense_category_report example 34"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_048.md) | [כל המבחנים](README.md)

</div>
