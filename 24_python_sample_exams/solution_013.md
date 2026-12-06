<div dir="rtl">

# פתרון מבחן דוגמה 013

[חזרה למבחן](exam_013.md) | [כל המבחנים](README.md)

---

מומלץ לנסות לפתור כל שאלה באופן עצמאי לפני צפייה בפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

מוסיפים את ספרת היחידות ומחסרים את סכום הספרות לסירוגין של יתר המספר.

כך סימן כל ספרה מתהפך בכל רמה של הרקורסיה.

### קוד הפתרון

<div dir="ltr">

```python
def alternating_digit_sum(num):
    if num < 10:
        return num
    return num % 10 - alternating_digit_sum(num // 10)
```

</div>

---

## שאלה 2: מחרוזות והתאמה לתבנית

### דרך הפתרון

בודקים תחילה שאורך המילה שווה לאורך התבנית.

לכל תו בתבנית בודקים את כלל ההתאמה שלו, ומוסיפים לתוצאה כל מילה שעברה את כל הבדיקות.

### קוד הפתרון

<div dir="ltr">

```python
def filter_by_pattern(text, pattern):
    def matches(word):
        if len(word) != len(pattern):
            return False
        for i in range(len(word)):
            if pattern[i] == "#":
                if word[i] not in "0123456789":
                    return False
            elif pattern[i] != "?" and word[i] != pattern[i]:
                return False
        return True

    return [word for word in text.split() if matches(word)]
```

</div>

---

## שאלה 3: אלגוריתמיקה ותור משימות

### דרך הפתרון

לכל עמדה מחשבים את זמן תחילת הטיפול האפשרי באמצעות המקסימום בין זמן ההגעה לזמן ההתפנות.

בוחרים את המינימום ושומרים את האינדקס הראשון בשוויון.

בסימולציה מעדכנים את זמן ההתפנות של העמדה הנבחרת, ובחישוב ההמתנה משתמשים בתוצאות הסימולציה.

### קוד הפתרון

<div dir="ltr">

```python
def choose_station(free_times, arrival):
    best = 0
    best_start = max(free_times[0], arrival)
    for i in range(1, len(free_times)):
        start = max(free_times[i], arrival)
        if start < best_start:
            best = i
            best_start = start
    return best, best_start


def simulate_service(jobs, station_count):
    free_times = [0] * station_count
    result = []
    for arrival, duration in jobs:
        station, start = choose_station(free_times, arrival)
        end = start + duration
        free_times[station] = end
        result.append((station, start, end))
    return result


def total_waiting_time(jobs, station_count):
    schedule = simulate_service(jobs, station_count)
    return sum(schedule[i][1] - jobs[i][0] for i in range(len(jobs)))
```

</div>

---

## שאלה 4: מבני נתונים וטבלת ליגה

### דרך הפתרון

בכל משחק מזהים אם הקבוצה שיחקה בבית או בחוץ ומחשבים נקודות ושערים מנקודת מבטה.

ממיינים את כל הקבוצות לפי שלושת המדדים בסדר יורד, כאשר המיון היציב שומר את סדר המאגר בשוויון מלא.

### קוד הפתרון

<div dir="ltr">

```python
def team_statistics(matches, team_id):
    points = 0
    goal_difference = 0
    goals_for = 0
    for match in matches:
        if match["home"] == team_id or match["away"] == team_id:
            if match["home"] == team_id:
                gf, ga = match["home_goals"], match["away_goals"]
            else:
                gf, ga = match["away_goals"], match["home_goals"]
            if gf > ga:
                points += 3
            elif gf == ga:
                points += 1
            goal_difference += gf - ga
            goals_for += gf
    return points, goal_difference, goals_for


def league_table(teams, matches):
    ranked = sorted(teams, key=lambda t: team_statistics(matches, t["id"]), reverse=True)
    return [team["name"] for team in ranked]
```

</div>

---

## בדיקות הרצה

<div dir="ltr">

```python
def main():
    assert alternating_digit_sum(1234) == 2
    assert alternating_digit_sum(81) == -7
    assert alternating_digit_sum(909) == 18
    assert alternating_digit_sum(1000) == -1
    assert alternating_digit_sum(0) == 0
    text = "AB12 AB99 Ab12 ABX2 A123 AB12"
    assert filter_by_pattern(text, "AB##") == ["AB12", "AB99", "AB12"]
    assert filter_by_pattern(text, "A?##") == ["AB12", "AB99", "Ab12", "A123", "AB12"]
    assert filter_by_pattern("cat car cut dog", "c?t") == ["cat", "cut"]
    assert filter_by_pattern("", "##") == []
    assert choose_station([8, 3, 12], 5) == (1, 5)
    assert choose_station([2, 3, 10], 5) == (0, 5)
    assert choose_station([9, 7, 7], 2) == (1, 7)
    jobs = [(0, 5), (1, 3), (2, 4), (6, 2), (6, 1)]
    assert simulate_service(jobs, 2) == [(0, 0, 5), (1, 1, 4), (1, 4, 8), (0, 6, 8), (0, 8, 9)]
    assert total_waiting_time(jobs, 2) == 4
    assert total_waiting_time([(0, 2), (0, 1)], 1) == 2
    assert total_waiting_time([], 3) == 0
    teams = [{"id": i, "name": n} for i, n in [(1, "Falcons"), (2, "Tigers"), (3, "Wolves"), (4, "Lions")]]
    matches = [{"home": h, "away": a, "home_goals": gf, "away_goals": ga} for h, a, gf, ga in [(1, 2, 2, 1), (3, 4, 0, 0), (1, 3, 1, 1), (2, 4, 3, 0), (3, 2, 2, 0), (4, 1, 1, 2)]]
    assert team_statistics(matches, 1) == (7, 2, 5)
    assert team_statistics(matches, 2) == (3, 0, 4)
    assert team_statistics(matches, 3) == (5, 2, 3)
    assert team_statistics(matches, 4) == (1, -4, 1)
    assert team_statistics(matches, 9) == (0, 0, 0)
    assert league_table(teams, matches) == ["Falcons", "Wolves", "Tigers", "Lions"]
    assert league_table(teams, []) == ["Falcons", "Tigers", "Wolves", "Lions"]
    assert league_table([], []) == []
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_013.md) | [כל המבחנים](README.md)

</div>
