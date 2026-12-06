<div dir="rtl">

# פתרון מבחן דוגמה 021

[חזרה למבחן](exam_021.md) | [כל המבחנים](README.md)

---

מומלץ לנסות לפתור כל שאלה באופן עצמאי לפני צפייה בפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

מיישמים את האלגוריתם הנתון בשאלה ישירות באמצעות רקורסיה.

כאשר המספר השני הוא אפס, המספר הראשון הוא המחלק המשותף המרבי.

### קוד הפתרון

<div dir="ltr">

```python
def greatest_common_divisor(first, second):
    if second == 0:
        return first
    return greatest_common_divisor(second, first % second)
```

</div>

---

## שאלה 2: מחרוזות וסיכום פעולות כספיות

### דרך הפתרון

מפצלים את הטקסט לפעולות ומדלגים על מקטעים ריקים באמצעות תנאי.

לכל מקטע אחר בודקים את המבנה, את סוג הפעולה ואת הסכום.

פעולה לא תקינה נספרת פעם אחת בלבד.

### קוד הפתרון

<div dir="ltr">

```python
def summarize_transactions(text):
    income = expenses = invalid = 0
    for part in text.split(";"):
        if part.strip():
            fields = part.split(":")
            if len(fields) != 2:
                invalid += 1
            else:
                kind = fields[0].strip().upper()
                amount = fields[1].strip()
                if kind not in ("IN", "OUT") or not amount.isascii() or not amount.isdigit():
                    invalid += 1
                elif kind == "IN":
                    income += int(amount)
                else:
                    expenses += int(amount)
    return income, expenses, invalid
```

</div>

---

## שאלה 3: רשימות וחלוקה מאוזנת

### דרך הפתרון

מחשבים את סכום שני חלקי הרשימה ואת ההפרש המוחלט.

בודקים את כל החיתוכים החוקיים לפי סדר האינדקסים, ולכן החיתוך הראשון נשמר בשוויון.

### קוד הפתרון

<div dir="ltr">

```python
def split_imbalance(numbers, index):
    left = sum(numbers[:index])
    right = sum(numbers[index:])
    return abs(left - right)


def best_balanced_split(numbers):
    best = (-1, -1)
    for i in range(1, len(numbers)):
        difference = split_imbalance(numbers, i)
        if best[0] == -1 or difference < best[1]:
            best = (i, difference)
    return best
```

</div>

---

## שאלה 4: מבני נתונים ותכנון הכנת מנות

### דרך הפתרון

מאחדים כמויות נדרשות של אותו מרכיב במילון.

מספר המנות המרבי של מתכון הוא המינימום מבין כמויות המלאי המחולקות בחלוקה שלמה בדרישת כל מרכיב.

### קוד הפתרון

<div dir="ltr">

```python
def recipe_requirements(recipes, recipe_id):
    result = {}
    for recipe in recipes:
        if recipe["id"] == recipe_id:
            for ingredient, amount in recipe["items"]:
                result[ingredient] = result.get(ingredient, 0) + amount
            return result
    return result


def possible_servings(ingredients, recipes):
    stock = {item["id"]: item["stock"] for item in ingredients}
    result = {}
    for recipe in recipes:
        required = recipe_requirements(recipes, recipe["id"])
        result[recipe["id"]] = min(stock[i] // amount for i, amount in required.items())
    return result
```

</div>

---

## בדיקות הרצה

<div dir="ltr">

```python
def main():
    assert greatest_common_divisor(48, 18) == 6
    assert greatest_common_divisor(18, 48) == 6
    assert greatest_common_divisor(17, 5) == 1
    assert greatest_common_divisor(12, 0) == 12
    assert greatest_common_divisor(0, 9) == 9
    assert greatest_common_divisor(8, 8) == 8
    assert summarize_transactions("IN:100; out:30;IN:20;OUT:5") == (120, 35, 0)
    assert summarize_transactions("IN:50;PAY:8;OUT:-4;bad; OUT:010 ") == (50, 10, 3)
    assert summarize_transactions("IN:0; ;OUT:0;;") == (0, 0, 0)
    assert summarize_transactions("IN:2:3;OUT:;IN:4.5") == (0, 0, 3)
    assert summarize_transactions("") == (0, 0, 0)
    numbers = [3, 1, 7, 2, 4]
    assert [split_imbalance(numbers, i) for i in range(1, 5)] == [11, 9, 5, 9]
    assert best_balanced_split(numbers) == (3, 5)
    assert best_balanced_split([1, 2, 1]) == (1, 2)
    assert best_balanced_split([-3, 5, 2]) == (2, 0)
    assert best_balanced_split([0, 0, 0]) == (1, 0)
    assert best_balanced_split([]) == (-1, -1)
    assert best_balanced_split([5]) == (-1, -1)
    ingredients = [{"id": 1, "stock": 1000}, {"id": 2, "stock": 600}, {"id": 3, "stock": 300}]
    recipes = [{"id": 11, "items": [(1, 200), (2, 100)]}, {"id": 12, "items": [(2, 150), (3, 50)]}, {"id": 13, "items": [(1, 100), (3, 40), (3, 60)]}]
    assert recipe_requirements(recipes, 11) == {1: 200, 2: 100}
    assert recipe_requirements(recipes, 13) == {1: 100, 3: 100}
    assert recipe_requirements(recipes, 99) == {}
    assert possible_servings(ingredients, recipes) == {11: 5, 12: 4, 13: 3}
    assert possible_servings(ingredients, []) == {}
    ingredients[2]["stock"] = 0
    assert possible_servings(ingredients, recipes) == {11: 5, 12: 0, 13: 0}
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_021.md) | [כל המבחנים](README.md)

</div>
