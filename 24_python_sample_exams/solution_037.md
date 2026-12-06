<div dir="rtl">

# פתרון מבחן דוגמה 037

[חזרה למבחן](exam_037.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

בודקים תחילה שהמחרוזת אינה ריקה ושאורכה מתחלק באורך המקטע.

באמצעות שארית החלוקה מוצאים לכל תו את מיקומו המקביל במקטע הראשון, ובודקים התאמה רקורסיבית.

### קוד הפתרון

<div dir="ltr">

```python
def is_periodic_text(text, block_size):
    if not text or len(text) % block_size != 0:
        return False

    def scan(i):
        if i == len(text):
            return True
        return text[i] == text[i % block_size] and scan(i + 1)

    return scan(block_size)
```

</div>

---

## שאלה 2: מחרוזות ומילים בעלות תווים ייחודיים

### דרך הפתרון

מזהים רצפים של אותיות באנגלית.

לכל מילה משווים את אורכה לגודל קבוצת האותיות שלה לאחר המרה לקטנות, ושומרים את כל המילים התקינות בעלות האורך המרבי.

### קוד הפתרון

<div dir="ltr">

```python
def longest_unique_letter_words(text):
    best = 0
    result = []
    word = ""
    for char in text + " ":
        if "A" <= char <= "Z" or "a" <= char <= "z":
            word += char
        elif word:
            length = len(word)
            if length == len(set(word.lower())):
                if length > best:
                    best = length
                    result = [word]
                elif length == best:
                    result.append(word)
            word = ""
    return result
```

</div>

---

## שאלה 3: רשימות דו ממדיות והמרת מבנה

### דרך הפתרון

לכל עמודה קוראים ערך מכל שורה ומוסיפים None במקום שבו אין תא מתאים.

מספר שורות התוצאה שווה לאורך השורה הארוכה ביותר, ואת כל שורות התוצאה יוצרים באמצעות סעיף א.

### קוד הפתרון

<div dir="ltr">

```python
def extract_padded_column(numbers, col):
    return [row[col] if col < len(row) else None for row in numbers]


def transpose_ragged_lists(numbers):
    width = max((len(row) for row in numbers), default=0)
    return [extract_padded_column(numbers, c) for c in range(width)]
```

</div>

---

## שאלה 4: מבני נתונים והטבות לקוחות

### דרך הפתרון

מסננים קופונים לפי סוג החברות וסכום הרכישה ומגבילים את ההנחה לסכום הרכישה.

בוחרים את ההנחה הגבוהה ביותר, ומעדכנים רק בשיפור ממש כדי לשמור על סדר המאגר בשוויון.

בדוח צוברים תשלום והנחה לכל לקוח ומחזירים קופונים שנבחרו לפי סדר המאגר.

### קוד הפתרון

<div dir="ltr">

```python
def best_coupon(customers, coupons, purchase):
    customer = next(c for c in customers if c["id"] == purchase["customer_id"])
    best_code = ""
    best_discount = 0
    for coupon in coupons:
        if coupon["level"] in ("all", customer["level"]) and purchase["amount"] >= coupon["minimum"]:
            discount = min(purchase["amount"], coupon["discount"])
            if discount > best_discount:
                best_code = coupon["code"]
                best_discount = discount
    return best_code, best_discount


def customer_savings_report(customers, coupons, purchases):
    totals = {c["id"]: (0, 0) for c in customers}
    used = set()
    for purchase in purchases:
        i = purchase["customer_id"]
        code, discount = best_coupon(customers, coupons, purchase)
        paid, saved = totals[i]
        totals[i] = (paid + purchase["amount"] - discount, saved + discount)
        if code:
            used.add(code)
    return totals, [c["code"] for c in coupons if c["code"] in used]
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן.

<div dir="ltr">

```python
def main():
    assert (is_periodic_text("abcabcabc", 3)) == (True), "is_periodic_text example 1"
    assert (is_periodic_text("ababab", 2)) == (True), "is_periodic_text example 2"
    assert (is_periodic_text("aaaa", 1)) == (True), "is_periodic_text example 3"
    assert (is_periodic_text("abcab", 3)) == (False), "is_periodic_text example 4"
    assert (is_periodic_text("abac", 2)) == (False), "is_periodic_text example 5"
    assert (is_periodic_text("Abab", 2)) == (False), "is_periodic_text example 6"
    assert (is_periodic_text("test", 4)) == (True), "is_periodic_text example 7"
    assert (is_periodic_text("", 1)) == (False), "is_periodic_text example 8"
    assert (longest_unique_letter_words("lamp, desk! apple noon")) == (["lamp", "desk"]), "longest_unique_letter_words example 9"
    assert (longest_unique_letter_words("AaBc frog FROG")) == (["frog", "FROG"]), "longest_unique_letter_words example 10"
    assert (longest_unique_letter_words("a1BC_de")) == (["BC", "de"]), "longest_unique_letter_words example 11"
    assert (longest_unique_letter_words("paper noon")) == ([]), "longest_unique_letter_words example 12"
    assert (longest_unique_letter_words("A a")) == (["A", "a"]), "longest_unique_letter_words example 13"
    assert (longest_unique_letter_words("")) == ([]), "longest_unique_letter_words example 14"
    numbers = [ [1, 2, 3], [4], [], [5, 6] ]
    assert (extract_padded_column(numbers, 0)) == ([1, 4, None, 5]), "extract_padded_column example 15"
    assert (extract_padded_column(numbers, 1)) == ([2, None, None, 6]), "extract_padded_column example 16"
    assert (extract_padded_column(numbers, 2)) == ([3, None, None, None]), "extract_padded_column example 17"
    assert (extract_padded_column(numbers, 5)) == ([None, None, None, None]), "extract_padded_column example 18"
    assert (extract_padded_column([], 0)) == ([]), "extract_padded_column example 19"
    assert (transpose_ragged_lists(numbers)) == ([ [1, 4, None, 5], [2, None, None, 6], [3, None, None, None] ]), "transpose_ragged_lists example 20"
    assert (transpose_ragged_lists([[1, 2], [3, 4]])) == ([[1, 3], [2, 4]]), "transpose_ragged_lists example 21"
    assert (transpose_ragged_lists([[], [7]])) == ([[None, 7]]), "transpose_ragged_lists example 22"
    assert (transpose_ragged_lists([[5, 6, 7]])) == ([[5], [6], [7]]), "transpose_ragged_lists example 23"
    assert (transpose_ragged_lists([[], []])) == ([]), "transpose_ragged_lists example 24"
    assert (transpose_ragged_lists([])) == ([]), "transpose_ragged_lists example 25"
    customers = [ {"id": 1, "name": "Dana", "level": "gold"}, {"id": 2, "name": "Avi", "level": "basic"}, {"id": 3, "name": "Noa", "level": "gold"} ]
    coupons = [ {"code": "SAVE10", "level": "all", "minimum": 50, "discount": 10}, {"code": "GOLD25", "level": "gold", "minimum": 100, "discount": 25}, {"code": "EXTRA25", "level": "all", "minimum": 200, "discount": 25}, {"code": "BIG40", "level": "all", "minimum": 300, "discount": 40} ]
    purchases = [ {"id": 101, "customer_id": 1, "amount": 120}, {"id": 102, "customer_id": 2, "amount": 220}, {"id": 103, "customer_id": 1, "amount": 250}, {"id": 104, "customer_id": 2, "amount": 40}, {"id": 105, "customer_id": 3, "amount": 350} ]
    assert (best_coupon(customers, coupons, purchases[0])) == (("GOLD25", 25)), "best_coupon example 26"
    assert (best_coupon(customers, coupons, purchases[1])) == (("EXTRA25", 25)), "best_coupon example 27"
    assert (best_coupon(customers, coupons, purchases[2])) == (("GOLD25", 25)), "best_coupon example 28"
    assert (best_coupon(customers, coupons, purchases[3])) == (("", 0)), "best_coupon example 29"
    assert (best_coupon(customers, coupons, purchases[4])) == (("BIG40", 40)), "best_coupon example 30"
    assert (customer_savings_report(customers, coupons, purchases)) == (( {1: (320, 50), 2: (235, 25), 3: (310, 40)}, ["GOLD25", "EXTRA25", "BIG40"] )), "customer_savings_report example 31"
    assert (customer_savings_report(customers, [], purchases)) == (({1: (370, 0), 2: (260, 0), 3: (350, 0)}, [])), "customer_savings_report example 32"
    assert (customer_savings_report(customers, coupons, [])) == (({1: (0, 0), 2: (0, 0), 3: (0, 0)}, [])), "customer_savings_report example 33"
    assert (customer_savings_report([], [], [])) == (({}, [])), "customer_savings_report example 34"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_037.md) | [כל המבחנים](README.md)

</div>
