<div dir="rtl">

# פתרון מבחן דוגמה 042

[חזרה למבחן](exam_042.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

מקדמים את האינדקס של כל רשימה בנפרד כאשר פוגשים אפס.

אם שני הערכים אינם אפס, משווים אותם ומקדמים את שני האינדקסים.

כאשר רשימה מסתיימת בודקים שגם השנייה הסתיימה לאחר דילוג על אפסים.

### קוד הפתרון

<div dir="ltr">

```python
def equal_ignoring_zeros(first, second):
    def scan(i, j):
        if i < len(first) and first[i] == 0:
            return scan(i + 1, j)
        if j < len(second) and second[j] == 0:
            return scan(i, j + 1)
        if i == len(first) or j == len(second):
            return i == len(first) and j == len(second)
        return first[i] == second[j] and scan(i + 1, j + 1)
    return scan(0, 0)
```

</div>

---

## שאלה 2: מחרוזות ופענוח קואורדינטות

### דרך הפתרון

מפרידים כל מקטע לשני רכיבים ומוודאים שכל רכיב הוא מספר שלם עם סימן אופציונלי.

לאחר ההמרה למספרים מסירים כפילויות לפי ערכי הקואורדינטות ולא לפי צורת הכתיבה.

### קוד הפתרון

<div dir="ltr">

```python
def parse_unique_points(text):
    def parse_number(part):
        part = part.strip()
        digits = part[1:] if part and part[0] in "+-" else part
        if not digits or any(c not in "0123456789" for c in digits):
            return None
        return int(part)

    result = []
    seen = set()
    for part in text.split(";"):
        fields = part.split(",")
        if len(fields) == 2:
            x, y = parse_number(fields[0]), parse_number(fields[1])
            if x is not None and y is not None and (x, y) not in seen:
                result.append((x, y))
                seen.add((x, y))
    return result
```

</div>

---

## שאלה 3: רשימות דו ממדיות והשוואת קבוצות ערכים

### דרך הפתרון

חיתוך קבוצות נותן את הערכים המשותפים ללא כפילויות.

סורקים את כל זוגות הרשימות פעם אחת ושומרים רק זוגות בעלי ציון מרבי חיובי.

### קוד הפתרון

<div dir="ltr">

```python
def shared_distinct_count(first, second):
    return len(set(first) & set(second))


def most_similar_group_pairs(groups):
    best = 0
    pairs = []
    for i in range(len(groups)):
        for j in range(i + 1, len(groups)):
            score = shared_distinct_count(groups[i], groups[j])
            if score > best:
                best = score
                pairs = [(i, j)]
            elif score == best and score > 0:
                pairs.append((i, j))
    return pairs, best
```

</div>

---

## שאלה 4: מבני נתונים וניהול הרשאות

### דרך הפתרון

ממפים את התפקידים ומסרקים את הרשאות המשתמש לפי הסדר הנדרש.

מסננים הרשאות חסומות וכפילויות.

בדוח בודקים אילו הרשאות מתוך הדרישות חסרות לכל משתמש.

### קוד הפתרון

<div dir="ltr">

```python
def effective_permissions(roles, users, user_id):
    user = next((u for u in users if u["id"] == user_id), None)
    if user is None:
        return []
    catalog = {role["id"]: role["permissions"] for role in roles}
    blocked = set(user["blocked"])
    result = []
    seen = set()
    for role_id in user["roles"]:
        for permission in catalog[role_id]:
            if permission not in blocked and permission not in seen:
                result.append(permission)
                seen.add(permission)
    return result


def permission_access_report(roles, users, required):
    allowed = []
    missing = {}
    required = list(dict.fromkeys(required))
    for user in users:
        permissions = set(effective_permissions(roles, users, user["id"]))
        absent = [p for p in required if p not in permissions]
        if absent:
            missing[user["id"]] = absent
        else:
            allowed.append(user["name"])
    return allowed, missing
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן וכוללות בדיקת מצב הקלט כאשר נדרש עדכון במקום.

<div dir="ltr">

```python
def main():
    assert (equal_ignoring_zeros([0, 3, 0, 5], [3, 5, 0])) == (True), "equal_ignoring_zeros example 1"
    assert (equal_ignoring_zeros([1, 2, 0], [0, 2, 1])) == (False), "equal_ignoring_zeros example 2"
    assert (equal_ignoring_zeros([0, 0], [])) == (True), "equal_ignoring_zeros example 3"
    assert (equal_ignoring_zeros([4, 0, 4], [4])) == (False), "equal_ignoring_zeros example 4"
    assert (equal_ignoring_zeros([-2, 0, 7], [-2, 7])) == (True), "equal_ignoring_zeros example 5"
    assert (equal_ignoring_zeros([], [])) == (True), "equal_ignoring_zeros example 6"
    assert (parse_unique_points("2,5;-3,4;0,0;2,5")) == ([(2, 5), (-3, 4), (0, 0)]), "parse_unique_points example 7"
    assert (parse_unique_points(" +02 , -0 ;2,0;bad;1,2,3")) == ([(2, 0)]), "parse_unique_points example 8"
    assert (parse_unique_points("1,;-,2;3.5,2;1 2,3;4,-7")) == ([(4, -7)]), "parse_unique_points example 9"
    assert (parse_unique_points("1,-2;-1,2;+1,-02")) == ([(1, -2), (-1, 2)]), "parse_unique_points example 10"
    assert (parse_unique_points("")) == ([]), "parse_unique_points example 11"
    groups = [ [1, 2, 2, 3], [2, 3, 4], [1, 3, 4, 4], [8], [] ]
    assert (shared_distinct_count(groups[0], groups[1])) == (2), "shared_distinct_count example 12"
    assert (shared_distinct_count(groups[0], groups[2])) == (2), "shared_distinct_count example 13"
    assert (shared_distinct_count([4, 4, 4], [4, 4])) == (1), "shared_distinct_count example 14"
    assert (shared_distinct_count([-2, 0], [0, -2, 5])) == (2), "shared_distinct_count example 15"
    assert (shared_distinct_count([1], [2])) == (0), "shared_distinct_count example 16"
    assert (shared_distinct_count([], [1])) == (0), "shared_distinct_count example 17"
    assert (most_similar_group_pairs(groups)) == (([(0, 1), (0, 2), (1, 2)], 2)), "most_similar_group_pairs example 18"
    assert (most_similar_group_pairs([[7, 7], [7], [8]])) == (([(0, 1)], 1)), "most_similar_group_pairs example 19"
    assert (most_similar_group_pairs([[1], [2], []])) == (([], 0)), "most_similar_group_pairs example 20"
    assert (most_similar_group_pairs([[1, 2]])) == (([], 0)), "most_similar_group_pairs example 21"
    assert (most_similar_group_pairs([])) == (([], 0)), "most_similar_group_pairs example 22"
    roles = [ {"id": 1, "permissions": ["read", "write"]}, {"id": 2, "permissions": ["read", "export"]}, {"id": 3, "permissions": ["delete", "write"]} ]
    users = [ {"id": 101, "name": "Dana", "roles": [2, 1], "blocked": ["write"]}, {"id": 102, "name": "Avi", "roles": [1, 3], "blocked": []}, {"id": 103, "name": "Noa", "roles": [], "blocked": ["read"]}, {"id": 104, "name": "Eli", "roles": [2], "blocked": ["export"]} ]
    assert (effective_permissions(roles, users, 101)) == (["read", "export"]), "effective_permissions example 23"
    assert (effective_permissions(roles, users, 102)) == (["read", "write", "delete"]), "effective_permissions example 24"
    assert (effective_permissions(roles, users, 103)) == ([]), "effective_permissions example 25"
    assert (effective_permissions(roles, users, 104)) == (["read"]), "effective_permissions example 26"
    assert (effective_permissions(roles, users, 999)) == ([]), "effective_permissions example 27"
    assert (permission_access_report(roles, users, ["read", "write"])) == ((["Avi"], {101: ["write"], 103: ["read", "write"], 104: ["write"]})), "permission_access_report example 28"
    assert (permission_access_report(roles, users, ["export", "export"])) == ((["Dana"], {102: ["export"], 103: ["export"], 104: ["export"]})), "permission_access_report example 29"
    assert (permission_access_report(roles, users, [])) == ((["Dana", "Avi", "Noa", "Eli"], {})), "permission_access_report example 30"
    assert (permission_access_report(roles, [], ["read"])) == (([], {})), "permission_access_report example 31"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_042.md) | [כל המבחנים](README.md)

</div>
