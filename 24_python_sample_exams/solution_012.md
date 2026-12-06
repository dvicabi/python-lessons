<div dir="rtl">

# פתרון מבחן דוגמה 012

[חזרה למבחן](exam_012.md) | [כל המבחנים](README.md)

---

מומלץ לנסות לפתור כל שאלה באופן עצמאי לפני צפייה בפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

בכל קריאה משלבים את ספרות היחידות של שני המספרים לאחר טיפול רקורסיבי בשאר הספרות.

מכפילים את התוצאה הקודמת ב־100 כדי לשמור על מיקום האפסים.

### קוד הפתרון

<div dir="ltr">

```python
def interleave_numbers(first, second):
    if first < 10 and second < 10:
        return first * 10 + second
    return interleave_numbers(first // 10, second // 10) * 100 + (first % 10) * 10 + second % 10
```

</div>

---

## שאלה 2: מחרוזות והשוואת גרסאות

### דרך הפתרון

משווים רכיבים מספריים משמאל לימין.

כאשר רכיב חסר באחת הגרסאות משתמשים באפס, ולא בהשוואת מחרוזות שלמות.

### קוד הפתרון

<div dir="ltr">

```python
def compare_versions(version1, version2):
    a = version1.split(".")
    b = version2.split(".")
    for i in range(max(len(a), len(b))):
        x = int(a[i]) if i < len(a) else 0
        y = int(b[i]) if i < len(b) else 0
        if x > y:
            return 1
        if x < y:
            return -1
    return 0
```

</div>

---

## שאלה 3: רשימות ממוינות וספירת מופעים

### דרך הפתרון

מנצלים את המיון כדי לספור כל רצף של ערכים זהים במעבר אחד.

ממזגים את שתי ההיסטוגרמות באמצעות שני אינדקסים, ומחברים ספירות כאשר הערכים שווים.

### קוד הפתרון

<div dir="ltr">

```python
def sorted_histogram(numbers):
    result = []
    for value in numbers:
        if result and result[-1][0] == value:
            result[-1] = (value, result[-1][1] + 1)
        else:
            result.append((value, 1))
    return result


def merged_histogram(first, second):
    a = sorted_histogram(first)
    b = sorted_histogram(second)
    i = j = 0
    result = []
    while i < len(a) and j < len(b):
        if a[i][0] < b[j][0]:
            result.append(a[i])
            i += 1
        elif a[i][0] > b[j][0]:
            result.append(b[j])
            j += 1
        else:
            result.append((a[i][0], a[i][1] + b[j][1]))
            i += 1
            j += 1
    return result + a[i:] + b[j:]
```

</div>

---

## שאלה 4: מבני נתונים והמלצות סרטים

### דרך הפתרון

מחשבים את כמות הדירוגים והממוצע של סרט.

מסננים את הסרטים לפי הזאנר, הדירוגים הקודמים של המשתמש וכמות הדירוגים המינימלית, ושומרים את כל הסרטים בעלי הממוצע המרבי.

### קוד הפתרון

<div dir="ltr">

```python
def movie_rating_stats(ratings, movie_id):
    scores = [r["score"] for r in ratings if r["movie_id"] == movie_id]
    if not scores:
        return 0, 0
    return len(scores), sum(scores) / len(scores)


def recommend_movies(movies, ratings, user, genre, min_reviews):
    seen = {r["movie_id"] for r in ratings if r["user"] == user}
    best = None
    result = []
    for movie in movies:
        i = movie["id"]
        if movie["genre"] == genre and i not in seen:
            count, average = movie_rating_stats(ratings, i)
            if count >= min_reviews:
                if best is None or average > best:
                    best = average
                    result = [movie["title"]]
                elif average == best:
                    result.append(movie["title"])
    return result
```

</div>

---

## בדיקות הרצה

<div dir="ltr">

```python
def main():
    assert interleave_numbers(123, 456) == 142536
    assert interleave_numbers(105, 207) == 120057
    assert interleave_numbers(12, 90) == 1920
    assert interleave_numbers(0, 8) == 8
    assert interleave_numbers(0, 0) == 0
    assert compare_versions("1.10", "1.2") == 1
    assert compare_versions("2.0", "2") == 0
    assert compare_versions("3.01.0", "3.1") == 0
    assert compare_versions("1", "1.0.1") == -1
    assert sorted_histogram([-2, -2, 1, 1, 1, 5, 9, 9]) == [(-2, 2), (1, 3), (5, 1), (9, 2)]
    assert sorted_histogram([]) == []
    assert merged_histogram([1, 1, 4, 7, 7], [1, 2, 2, 7, 9]) == [(1, 3), (2, 2), (4, 1), (7, 3), (9, 1)]
    assert merged_histogram([], [3, 3, 8]) == [(3, 2), (8, 1)]
    assert merged_histogram([-1, -1], [-1, -1, -1]) == [(-1, 5)]
    assert merged_histogram([], []) == []
    movies = [{"id": 101, "title": "Orbit", "genre": "Sci-Fi"}, {"id": 102, "title": "Signal", "genre": "Sci-Fi"}, {"id": 103, "title": "Harbor", "genre": "Drama"}, {"id": 104, "title": "Nova", "genre": "Sci-Fi"}, {"id": 105, "title": "Beyond", "genre": "Sci-Fi"}]
    ratings = [{"movie_id": i, "user": u, "score": s} for i, u, s in [(101, "Dana", 5), (101, "Avi", 4), (102, "Avi", 5), (102, "Noa", 3), (103, "Dana", 4), (104, "Avi", 4), (104, "Noa", 4), (105, "Noa", 5)]]
    assert movie_rating_stats(ratings, 101) == (2, 4.5)
    assert movie_rating_stats(ratings, 999) == (0, 0)
    assert recommend_movies(movies, ratings, "Dana", "Sci-Fi", 2) == ["Signal", "Nova"]
    assert recommend_movies(movies, ratings, "Dana", "Sci-Fi", 1) == ["Beyond"]
    assert recommend_movies(movies, ratings, "Ron", "Sci-Fi", 2) == ["Orbit"]
    assert recommend_movies(movies, ratings, "Dana", "Drama", 1) == []
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_012.md) | [כל המבחנים](README.md)

</div>
