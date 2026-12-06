<div dir="rtl">

# פתרון מבחן דוגמה 003

[חזרה למבחן](exam_003.md) | [כל המבחנים](README.md)

---

מומלץ לנסות לפתור כל שאלה באופן עצמאי לפני צפייה בפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

מדפיסים כל תו מהסוף להתחלה בעזרת אינדקס.

פסיק מודפס רק כאשר יש תו נוסף לאחריו, ללא בניית מחרוזת עזר.

### קוד הפתרון

<div dir="ltr">

```python
def reverse_text(the_text):
    def show(i):
        if i < 0:
            return
        print(the_text[i], end="")
        if i > 0:
            print(",", end="")
        show(i - 1)

    show(len(the_text) - 1)
    print()
```

</div>

---

## שאלה 2: מחרוזות

### דרך הפתרון

מפרידים את המילים ומסירים סיומת אחת בהתאם לכללים.

משתמשים בסיומות כפי שהן מופיעות בשאלה, ללא כללי דקדוק נוספים.

### קוד הפתרון

<div dir="ltr">

```python
def lemmatized_words(sentence):
    result = []
    for word in sentence.split():
        if word.endswith("ing"):
            word = word[:-3]
        elif word.endswith("ed"):
            word = word[:-2]
        elif word.endswith("s"):
            word = word[:-1]
        result.append(word)
    return result
```

</div>

---

## שאלה 3: מטריצות

### דרך הפתרון

ממירים אינדקס יחידני באמצעות הפחתת אורכי השורות.

במהלך המעבר שומרים את האינדקסים שנבדקו כדי לזהות מעגל.

עבור אינדקס בלתי תקין מוחזר None, ועבור מטריצה ללא תא התחלה מוחזר False.

### קוד הפתרון

<div dir="ltr">

```python
def get_index_from_single_value(numbers, index):
    if index < 0:
        return None
    for r in range(len(numbers)):
        if index < len(numbers[r]):
            return (r, index)
        index -= len(numbers[r])
    return None


def is_perfect_lists(lists):
    if not lists or not lists[0]:
        return False
    total = sum(len(row) for row in lists)
    visited = set()
    index = 0
    while index not in visited:
        position = get_index_from_single_value(lists, index)
        if position is None:
            return False
        visited.add(index)
        r, c = position
        value = lists[r][c]
        if value == 0:
            return len(visited) == total
        index = value
    return False
```

</div>

---

## שאלה 4: מבני נתונים

### דרך הפתרון

יוצרים מיפוי מזהים לשמות כדי לשמור על סדר השחקנים בקבוצה.

בהעברה מוודאים תחילה שכל הנתונים תקינים ורק אז מעדכנים את הקבוצות.

### קוד הפתרון

<div dir="ltr">

```python
def get_players_name_for_team(players, teams, team_name):
    names = {p["player_id"]: p["name"] for p in players}
    for team in teams:
        if team["name"] == team_name:
            return [names[i] for i in team["players"]]
    return []


def sign_player(players, teams, team_name, player_name):
    player_id = None
    target = None
    for p in players:
        if p["name"] == player_name:
            player_id = p["player_id"]
    for team in teams:
        if team["name"] == team_name:
            target = team
    if player_id is None or target is None:
        return False
    if player_id in target["players"]:
        return False
    for team in teams:
        if player_id in team["players"]:
            team["players"].remove(player_id)
    target["players"].append(player_id)
    return True
```

</div>

---

## בדיקות הרצה

העתיקו את כל פונקציות הפתרון לקובץ אחד והוסיפו את הפונקציה הבאה.

<div dir="ltr">

```python
def main():
    import io
    from contextlib import redirect_stdout
    buf = io.StringIO()
    with redirect_stdout(buf):
        reverse_text("koala")
    assert buf.getvalue() == "a,l,a,o,k\n"
    buf = io.StringIO()
    with redirect_stdout(buf):
        reverse_text("Koalas are great!")
    assert buf.getvalue() == "!,t,a,e,r,g, ,e,r,a, ,s,a,l,a,o,K\n"
    assert lemmatized_words("The cats love playing in the sand but yesterday played with dogs") == ["The", "cat", "love", "play", "in", "the", "sand", "but", "yesterday", "play", "with", "dog"]
    assert lemmatized_words("") == []
    assert get_index_from_single_value([[10, 20, 30], [40, 50, 60, 70], [80]], 5) == (1, 2)
    assert get_index_from_single_value([[], [4]], 0) == (1, 0)
    assert get_index_from_single_value([[4]], 1) is None
    assert is_perfect_lists([[3, 8, 9, 1, 6], [7, 0, 2, 5, 4]])
    assert not is_perfect_lists([[2, 8, 3], [0, 5, 6, 9], [7, 4, 1]])
    assert not is_perfect_lists([[2, 4, 3], [9, 5, 6, 8], [7, 1, 2]])
    assert is_perfect_lists([[0]])
    assert not is_perfect_lists([])
    players = [{"player_id": 501, "name": "gogo"}, {"player_id": 502, "name": "momo"}, {"player_id": 504, "name": "dodo"}]
    teams = [{"name": "Liverpool", "players": [502, 504]}, {"name": "Inter", "players": [501]}]
    assert get_players_name_for_team(players, teams, "Liverpool") == ["momo", "dodo"]
    assert sign_player(players, teams, "Inter", "momo")
    assert teams == [{"name": "Liverpool", "players": [504]}, {"name": "Inter", "players": [501, 502]}]
    assert not sign_player(players, teams, "Inter", "momo")
    assert not sign_player(players, teams, "Missing", "momo")
```

</div>

הפעילו את הפונקציה מתוך סביבת ההרצה או בעזרת כלי הבדיקות של המאגר.

[חזרה למבחן](exam_003.md) | [כל המבחנים](README.md)

</div>
