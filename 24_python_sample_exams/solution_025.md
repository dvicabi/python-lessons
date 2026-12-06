<div dir="rtl">

# פתרון מבחן דוגמה 025

[חזרה למבחן](exam_025.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה ותקינות סוגריים

### דרך הפתרון

פונקציית העזר שומרת את האינדקס, העומק הנוכחי והעומק המרבי.

סוגר סוגר בעומק אפס מציין שגיאה, ובסיום בודקים שהעומק חזר לאפס.

### קוד הפתרון

<div dir="ltr">

```python
def max_parenthesis_depth(text):
    def scan(i, depth, best):
        if depth < 0:
            return -1
        if i == len(text):
            return best if depth == 0 else -1
        if text[i] == "(":
            depth += 1
        elif text[i] == ")":
            depth -= 1
        return scan(i + 1, depth, max(best, depth))

    return scan(0, 0, 0)
```

</div>

---

## שאלה 2: מחרוזות והסתרת מידע

### דרך הפתרון

קוראים בכל פעם רצף של אותיות וספרות.

אם אורכו מספיק, שומרים את שני תווי הקצה ומחליפים את התווים הפנימיים בכוכביות.

מפרידים מועתקים ללא שינוי.

### קוד הפתרון

<div dir="ltr">

```python
def mask_words(text, minimum_length):
    result = []
    i = 0
    while i < len(text):
        if text[i].isalnum():
            j = i + 1
            while j < len(text) and text[j].isalnum():
                j += 1
            if j - i >= minimum_length:
                result.append(text[i] + "*" * (j - i - 2) + text[j - 1])
            else:
                result.append(text[i:j])
            i = j
        else:
            result.append(text[i])
            i += 1
    return "".join(result)
```

</div>

---

## שאלה 3: מטריצות דלילות

### דרך הפתרון

מקודדים את ממדי המטריצה ואת כל התאים השונים מאפס.

לחיבור יוצרים מטריצת אפסים ומעדכנים רק את המיקומים שבשני הייצוגים הדלילים.

### קוד הפתרון

<div dir="ltr">

```python
def encode_sparse_matrix(matrix):
    rows = len(matrix)
    cols = len(matrix[0]) if rows else 0
    cells = []
    for r in range(rows):
        for c in range(cols):
            if matrix[r][c] != 0:
                cells.append((r, c, matrix[r][c]))
    return rows, cols, cells


def add_sparse_matrices(first, second):
    rows, cols, a = encode_sparse_matrix(first)
    other_rows, other_cols, b = encode_sparse_matrix(second)
    if (rows, cols) != (other_rows, other_cols):
        return []
    result = [[0] * cols for r in range(rows)]
    for r, c, value in a + b:
        result[r][c] += value
    return result
```

</div>

---

## שאלה 4: מבני נתונים וניהול תרומות

### דרך הפתרון

סוכמים תרומות לפי תורם לפני חישוב התוספת המוגבלת ל־100 שקלים לתורם.

מגבילים גם את סכום התוספת הכולל לפי תקרת המיזם.

בדוח משווים את הסכום המשותף ליעד.

### קוד הפתרון

<div dir="ltr">

```python
def campaign_funding(campaigns, donations, campaign_id):
    campaign = next((c for c in campaigns if c["id"] == campaign_id), None)
    if campaign is None:
        return -1, -1
    donors = {}
    for donation in donations:
        if donation["campaign_id"] == campaign_id:
            i = donation["donor_id"]
            donors[i] = donors.get(i, 0) + donation["amount"]
    original = sum(donors.values())
    matching = sum(min(100, amount) for amount in donors.values())
    return original, min(matching, campaign["match_cap"])


def campaign_progress(campaigns, donations):
    complete = []
    missing = {}
    for campaign in campaigns:
        original, matching = campaign_funding(campaigns, donations, campaign["id"])
        remaining = campaign["goal"] - original - matching
        if remaining <= 0:
            complete.append(campaign["name"])
        else:
            missing[campaign["name"]] = remaining
    return complete, missing
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן.

<div dir="ltr">

```python
def main():
    assert (max_parenthesis_depth("(a(b)c)")) == (2), "max_parenthesis_depth example 1"
    assert (max_parenthesis_depth("(()())")) == (2), "max_parenthesis_depth example 2"
    assert (max_parenthesis_depth("((()))()")) == (3), "max_parenthesis_depth example 3"
    assert (max_parenthesis_depth("())(")) == (-1), "max_parenthesis_depth example 4"
    assert (max_parenthesis_depth("(abc")) == (-1), "max_parenthesis_depth example 5"
    assert (max_parenthesis_depth("a+b")) == (0), "max_parenthesis_depth example 6"
    assert (max_parenthesis_depth("")) == (0), "max_parenthesis_depth example 7"
    assert (mask_words("Hello, Dana!", 4)) == ("H***o, D**a!"), "mask_words example 8"
    assert (mask_words("AB 12345 X-987", 3)) == ("AB 1***5 X-9*7"), "mask_words example 9"
    assert (mask_words("user_name  code42", 4)) == ("u**r_n**e  c****2"), "mask_words example 10"
    assert (mask_words("short and tiny", 6)) == ("short and tiny"), "mask_words example 11"
    assert (mask_words("abc", 3)) == ("a*c"), "mask_words example 12"
    assert (mask_words("", 3)) == (""), "mask_words example 13"
    matrix = [ [0, 5, 0, 0], [2, 0, 0, 7], [0, 0, 0, 0] ]
    assert (encode_sparse_matrix(matrix)) == ((3, 4, [(0, 1, 5), (1, 0, 2), (1, 3, 7)])), "encode_sparse_matrix example 14"
    assert (encode_sparse_matrix([[0, -3], [0, 0]])) == ((2, 2, [(0, 1, -3)])), "encode_sparse_matrix example 15"
    assert (encode_sparse_matrix([[0, 0], [0, 0]])) == ((2, 2, [])), "encode_sparse_matrix example 16"
    assert (encode_sparse_matrix([[], []])) == ((2, 0, [])), "encode_sparse_matrix example 17"
    assert (encode_sparse_matrix([])) == ((0, 0, [])), "encode_sparse_matrix example 18"
    first = [ [0, 5, 0], [2, 0, 7] ]
    second = [ [1, -5, 0], [0, 3, 4] ]
    assert (add_sparse_matrices(first, second)) == ([ [1, 0, 0], [2, 3, 11] ]), "add_sparse_matrices example 19"
    assert (add_sparse_matrices([[0, 0]], [[4, -2]])) == ([[4, -2]]), "add_sparse_matrices example 20"
    assert (add_sparse_matrices([[1]], [[2, 3]])) == ([]), "add_sparse_matrices example 21"
    assert (add_sparse_matrices([[], []], [[], []])) == ([[], []]), "add_sparse_matrices example 22"
    assert (add_sparse_matrices([], [])) == ([]), "add_sparse_matrices example 23"
    campaigns = [ {"id": 1, "name": "Books", "goal": 500, "match_cap": 250}, {"id": 2, "name": "Computers", "goal": 400, "match_cap": 100}, {"id": 3, "name": "Food", "goal": 300, "match_cap": 200}, {"id": 4, "name": "Music", "goal": 100, "match_cap": 0} ]
    donations = [ {"campaign_id": 1, "donor_id": 11, "amount": 70}, {"campaign_id": 1, "donor_id": 11, "amount": 60}, {"campaign_id": 1, "donor_id": 12, "amount": 120}, {"campaign_id": 1, "donor_id": 13, "amount": 80}, {"campaign_id": 2, "donor_id": 11, "amount": 160}, {"campaign_id": 2, "donor_id": 14, "amount": 50}, {"campaign_id": 4, "donor_id": 15, "amount": 100} ]
    assert (campaign_funding(campaigns, donations, 1)) == ((330, 250)), "campaign_funding example 24"
    assert (campaign_funding(campaigns, donations, 2)) == ((210, 100)), "campaign_funding example 25"
    assert (campaign_funding(campaigns, donations, 3)) == ((0, 0)), "campaign_funding example 26"
    assert (campaign_funding(campaigns, donations, 4)) == ((100, 0)), "campaign_funding example 27"
    assert (campaign_funding(campaigns, donations, 9)) == ((-1, -1)), "campaign_funding example 28"
    assert (campaign_progress(campaigns, donations)) == ((["Books", "Music"], {"Computers": 90, "Food": 300})), "campaign_progress example 29"
    assert (campaign_progress(campaigns, [])) == (([], {"Books": 500, "Computers": 400, "Food": 300, "Music": 100})), "campaign_progress example 30"
    assert (campaign_progress([], [])) == (([], {})), "campaign_progress example 31"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_025.md) | [כל המבחנים](README.md)

</div>
