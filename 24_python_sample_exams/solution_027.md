<div dir="rtl">

# פתרון מבחן דוגמה 027

[חזרה למבחן](exam_027.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

סורקים את המחרוזת באמצעות אינדקס רקורסיבי ושומרים את מיקום המופע הראשון והאחרון.

לאחר הסריקה מחזירים את ההפרש או מינוס 1 כאשר אין התאמה.

### קוד הפתרון

<div dir="ltr">

```python
def character_span(text, char):
    def scan(i, first, last):
        if i == len(text):
            return -1 if first == -1 else last - first
        if text[i] == char:
            if first == -1:
                first = i
            last = i
        return scan(i + 1, first, last)

    return scan(0, -1, -1)
```

</div>

---

## שאלה 2: מחרוזות ויצירת ראשי תיבות

### דרך הפתרון

מחליפים מקפים ברווחים ומפצלים למילים.

מסננים את המילים שיש להתעלם מהן, ובמקרה שכל המילים סוננו חוזרים לרשימה המקורית.

### קוד הפתרון

<div dir="ltr">

```python
def organization_code(name, ignored_words):
    words = name.replace("-", " ").split()
    ignored = {word.lower() for word in ignored_words}
    selected = [word for word in words if word.lower() not in ignored]
    if not selected:
        selected = words
    return "".join(word[0].upper() for word in selected)
```

</div>

---

## שאלה 3: רשימות וסכום מצטבר

### דרך הפתרון

מחשבים את רמות המלאי החל מאפס.

המלאי ההתחלתי הדרוש הוא הערך המוחלט של הרמה השלילית הנמוכה ביותר, או אפס אם אין רמה שלילית.

מוסיפים אותו לרמה האחרונה לקבלת המלאי הסופי.

### קוד הפתרון

<div dir="ltr">

```python
def inventory_levels(changes, initial):
    result = []
    current = initial
    for change in changes:
        current += change
        result.append(current)
    return result


def minimum_initial_inventory(changes):
    levels = inventory_levels(changes, 0)
    if not levels:
        return 0, 0
    initial = max(0, -min(levels))
    return initial, initial + levels[-1]
```

</div>

---

## שאלה 4: מבני נתונים ושיבוץ טכנאים

### דרך הפתרון

מאתרים את הטכנאים שמחזיקים בהתמחות ומשרתים את האזור.

בכל שיבוץ בוחרים מביניהם את בעל העומס המזערי, תוך שמירה על סדר המאגר בשוויון.

מעדכנים עומסים במילון נפרד.

### קוד הפתרון

<div dir="ltr">

```python
def eligible_technicians(technicians, ticket):
    return [t["id"] for t in technicians
            if ticket["skill"] in t["skills"] and ticket["area"] in t["areas"]]


def assign_service_tickets(technicians, tickets):
    assigned = {t["id"]: [] for t in technicians}
    loads = {t["id"]: 0 for t in technicians}
    unassigned = []
    for ticket in tickets:
        eligible = eligible_technicians(technicians, ticket)
        if not eligible:
            unassigned.append(ticket["id"])
        else:
            chosen = min(eligible, key=lambda i: loads[i])
            assigned[chosen].append(ticket["id"])
            loads[chosen] += ticket["minutes"]
    return assigned, unassigned
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן.

<div dir="ltr">

```python
def main():
    assert (character_span("abracadabra", "a")) == (10), "character_span example 1"
    assert (character_span("banana", "n")) == (2), "character_span example 2"
    assert (character_span("abc", "b")) == (0), "character_span example 3"
    assert (character_span("AaA", "a")) == (0), "character_span example 4"
    assert (character_span("abc", "z")) == (-1), "character_span example 5"
    assert (character_span("", "a")) == (-1), "character_span example 6"
    assert (organization_code("School of Computer Science", ["of", "the"])) == ("SCS"), "organization_code example 7"
    assert (organization_code("  Data--and-AI Lab ", ["AND"])) == ("DAL"), "organization_code example 8"
    assert (organization_code("of-the", ["of", "the"])) == ("OT"), "organization_code example 9"
    assert (organization_code("3D Design Center", [])) == ("3DC"), "organization_code example 10"
    assert (organization_code(" - -- ", ["of"])) == (""), "organization_code example 11"
    changes = [-4, 2, -5, 8, -3]
    assert (inventory_levels(changes, 0)) == ([-4, -2, -7, 1, -2]), "inventory_levels example 12"
    assert (inventory_levels(changes, 7)) == ([3, 5, 0, 8, 5]), "inventory_levels example 13"
    assert (inventory_levels([3, -1], 2)) == ([5, 4]), "inventory_levels example 14"
    assert (inventory_levels([], 10)) == ([]), "inventory_levels example 15"
    assert (minimum_initial_inventory(changes)) == ((7, 5)), "minimum_initial_inventory example 16"
    assert (minimum_initial_inventory([2, 3, -1])) == ((0, 4)), "minimum_initial_inventory example 17"
    assert (minimum_initial_inventory([-5, -3])) == ((8, 0)), "minimum_initial_inventory example 18"
    assert (minimum_initial_inventory([4, -4, 4, -4])) == ((0, 0)), "minimum_initial_inventory example 19"
    assert (minimum_initial_inventory([])) == ((0, 0)), "minimum_initial_inventory example 20"
    technicians = [ {"id": 1, "name": "Dana", "skills": ["PC", "Network"], "areas": ["A", "B"]}, {"id": 2, "name": "Avi", "skills": ["PC"], "areas": ["A"]}, {"id": 3, "name": "Noa", "skills": ["Network"], "areas": ["B", "C"]} ]
    tickets = [ {"id": 101, "skill": "PC", "area": "A", "minutes": 40}, {"id": 102, "skill": "Network", "area": "B", "minutes": 20}, {"id": 103, "skill": "PC", "area": "A", "minutes": 30}, {"id": 104, "skill": "Network", "area": "C", "minutes": 50}, {"id": 105, "skill": "PC", "area": "C", "minutes": 15} ]
    assert (eligible_technicians(technicians, tickets[0])) == ([1, 2]), "eligible_technicians example 21"
    assert (eligible_technicians(technicians, tickets[1])) == ([1, 3]), "eligible_technicians example 22"
    assert (eligible_technicians(technicians, tickets[3])) == ([3]), "eligible_technicians example 23"
    assert (eligible_technicians(technicians, tickets[4])) == ([]), "eligible_technicians example 24"
    assert (assign_service_tickets(technicians, tickets)) == (({1: [101], 2: [103], 3: [102, 104]}, [105])), "assign_service_tickets example 25"
    assert (assign_service_tickets(technicians, [])) == (({1: [], 2: [], 3: []}, [])), "assign_service_tickets example 26"
    assert (assign_service_tickets([], tickets)) == (({}, [101, 102, 103, 104, 105])), "assign_service_tickets example 27"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_027.md) | [כל המבחנים](README.md)

</div>
