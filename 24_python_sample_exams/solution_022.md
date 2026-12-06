<div dir="rtl">

# פתרון מבחן דוגמה 022

[חזרה למבחן](exam_022.md) | [כל המבחנים](README.md)

---

מומלץ לנסות לפתור כל שאלה באופן עצמאי לפני צפייה בפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

משווים את ספרת היחידות לספרה שלפניה.

אם הן שוות, מדלגים על ספרת היחידות ומחזירים את תוצאת הרקורסיה.

אם הן שונות, מצרפים אותה לסוף המספר שהתקבל.

### קוד הפתרון

<div dir="ltr">

```python
def compress_digits(num):
    if num < 10:
        return num
    digit = num % 10
    rest = num // 10
    result = compress_digits(rest)
    if digit == rest % 10:
        return result
    return result * 10 + digit
```

</div>

---

## שאלה 2: מחרוזות וחלוקה לשורות

### דרך הפתרון

בונים בכל שלב שורה נוכחית.

אם הוספת מילה חורגת מהרוחב, סוגרים את השורה ופותחים חדשה.

מילה הארוכה מהרוחב נשמרת בשלמותה בשורה נפרדת.

### קוד הפתרון

<div dir="ltr">

```python
def wrap_words(text, width):
    result = []
    current = ""
    for word in text.split():
        if current and len(current) + 1 + len(word) > width:
            result.append(current)
            current = ""
        if len(word) > width:
            result.append(word)
        elif current:
            current += " " + word
        else:
            current = word
    if current:
        result.append(current)
    return result
```

</div>

---

## שאלה 3: מטריצות והזזת תאים

### דרך הפתרון

סורקים כל עמודה מלמטה למעלה ושומרים אינדקס כתיבה פנוי.

מעבירים כל חלק למקום הפנוי הבא, סופרים רק חלקים שמיקומם השתנה ולבסוף מאפסים את התאים שנותרו מעליהם.

### קוד הפתרון

<div dir="ltr">

```python
def compact_column(board, col):
    target = len(board) - 1
    moves = 0
    for r in range(len(board) - 1, -1, -1):
        if board[r][col] != 0:
            if r != target:
                board[target][col] = board[r][col]
                moves += 1
            target -= 1
    for r in range(target + 1):
        board[r][col] = 0
    return moves


def apply_gravity(board):
    if not board:
        return 0
    total = 0
    for c in range(len(board[0])):
        total += compact_column(board, c)
    return total
```

</div>

---

## שאלה 4: מבני נתונים וניהול חשבונות

### דרך הפתרון

מחשבים יתרה לכל חשבון באמצעות סימולציה של הפעולות לפי סדרן.

משיכה ללא יתרה מספקת מגדילה את מונה הדחיות בלבד.

בסעיף השני מפעילים את סעיף א עבור כל חשבון ומרכיבים את הדוח.

### קוד הפתרון

<div dir="ltr">

```python
def account_result(accounts, transactions, account_id):
    account = next((a for a in accounts if a["id"] == account_id), None)
    if account is None:
        return -1, -1
    balance = account["balance"]
    rejected = 0
    for transaction in transactions:
        if transaction["account_id"] == account_id:
            amount = transaction["amount"]
            if transaction["type"] == "deposit":
                balance += amount
            elif balance >= amount:
                balance -= amount
            else:
                rejected += 1
    return balance, rejected


def account_audit(accounts, transactions):
    balances = {}
    rejected = []
    for account in accounts:
        i = account["id"]
        balance, count = account_result(accounts, transactions, i)
        balances[i] = balance
        if count > 0:
            rejected.append(i)
    return balances, rejected
```

</div>

---

## בדיקות הרצה

<div dir="ltr">

```python
def main():
    assert compress_digits(11223321) == 12321
    assert compress_digits(1000220) == 1020
    assert compress_digits(7777) == 7
    assert compress_digits(121212) == 121212
    assert compress_digits(1000) == 10
    assert compress_digits(0) == 0
    assert wrap_words("one two three four", 7) == ["one two", "three", "four"]
    assert wrap_words("  I  love Python   ", 6) == ["I love", "Python"]
    assert wrap_words("hi enormous bye now", 7) == ["hi", "enormous", "bye now"]
    assert wrap_words("a b c d", 3) == ["a b", "c d"]
    assert wrap_words("long", 2) == ["long"]
    assert wrap_words("   ", 5) == []
    board = [[1, 0, 5], [0, 2, 0], [3, 0, 6], [0, 4, 0]]
    assert compact_column(board, 0) == 2
    assert board == [[0, 0, 5], [0, 2, 0], [1, 0, 6], [3, 4, 0]]
    assert compact_column(board, 0) == 0
    board = [[1, 0, 5], [0, 2, 0], [3, 0, 6], [0, 4, 0]]
    assert apply_gravity(board) == 5
    assert board == [[0, 0, 0], [0, 0, 0], [1, 2, 5], [3, 4, 6]]
    assert apply_gravity(board) == 0
    other = [[0, -2], [3, 0], [4, 7]]
    assert apply_gravity(other) == 1
    assert other == [[0, 0], [3, -2], [4, 7]]
    assert apply_gravity([]) == 0
    assert apply_gravity([[], []]) == 0
    accounts = [{"id": 1, "balance": 100}, {"id": 2, "balance": 50}, {"id": 3, "balance": 0}]
    transactions = [{"account_id": i, "type": t, "amount": a} for i, t, a in [(1, "withdraw", 120), (2, "deposit", 40), (1, "deposit", 80), (1, "withdraw", 120), (2, "withdraw", 90), (2, "withdraw", 1)]]
    assert account_result(accounts, transactions, 1) == (60, 1)
    assert account_result(accounts, transactions, 2) == (0, 1)
    assert account_result(accounts, transactions, 3) == (0, 0)
    assert account_result(accounts, transactions, 9) == (-1, -1)
    assert account_audit(accounts, transactions) == ({1: 60, 2: 0, 3: 0}, [1, 2])
    assert account_audit(accounts, []) == ({1: 100, 2: 50, 3: 0}, [])
    assert account_audit([], []) == ({}, [])
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_022.md) | [כל המבחנים](README.md)

</div>
