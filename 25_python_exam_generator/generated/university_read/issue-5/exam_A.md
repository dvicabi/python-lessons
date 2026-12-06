<div dir="rtl">

# אקדמיה · מבחן קריאת קוד · פעולות ואובייקטים

**מסלול:** אקדמיה · קריאת קוד

**גרסה:** A

**משך:** 120 דקות

**ניקוד:** 100 נקודות

[כל המבחנים](../../README.md) | [לפתרון המלא](solution_A.md) | [רמזים ודרכי פתרון](guide_A.md)

---

## הנחיות

קראו את הקוד בלי להריץ אותו.

כתבו את הפלט המדויק ובנו טבלת מעקב משלכם לפי הצורך.

**עומק קינון מרבי:** 3

---

## שאלה 1: בדיקת סימטריה באמצעות גבולות (27 נקודות)

קראו את התוכנית וכתבו את הפלט המדויק, כולל סדר השורות והרווחים.

נמקו את שינויי המשתנים.

אם תבחרו בטבלת מעקב, בנו אותה בעצמכם.

כל הנתונים והפעולות מופיעים בקוד.

קלט הנדרש לתוכנית, אם ישנו, מוצג בנפרד.

<div dir="ltr">

```python
def is_mirror(text, left, right):
    if left >= right:
        return True
    if text[left] != text[right]:
        return False
    return is_mirror(text, left + 1, right - 1)

text = 'level'
result = is_mirror(text, 0, len(text) - 1)
print(result)
```

</div>

---

## שאלה 2: רצף התראות ממושך (27 נקודות)

קראו את התוכנית וכתבו את הפלט המדויק, כולל סדר השורות והרווחים.

נמקו את שינויי המשתנים.

אם תבחרו בטבלת מעקב, בנו אותה בעצמכם.

כל הנתונים והפעולות מופיעים בקוד.

קלט הנדרש לתוכנית, אם ישנו, מוצג בנפרד.

<div dir="ltr">

```python
def longest_alert(readings, threshold):
    longest = 0
    current = 0
    for value in readings:
        if value >= threshold:
            current = current + 1
            if current > longest:
                longest = current
        else:
            current = 0
    return longest

readings = [12, 7, 8, 11, 10, 10, 12, 9]
result = longest_alert(readings, 9)
print(result)
```

</div>

---

## שאלה 3: תחום מותר כעצם (23 נקודות)

קראו את התוכנית וכתבו את הפלט המדויק, כולל סדר השורות והרווחים.

נמקו את שינויי המשתנים.

אם תבחרו בטבלת מעקב, בנו אותה בעצמכם.

כל הנתונים והפעולות מופיעים בקוד.

קלט הנדרש לתוכנית, אם ישנו, מוצג בנפרד.

<div dir="ltr">

```python
class AllowedRange:
    def __init__(self, low, high):
        self.low = low
        self.high = high

    def clamp(self, value):
        if value < self.low:
            return self.low
        if value > self.high:
            return self.high
        return value

allowed = AllowedRange(19, 26)
result = allowed.clamp(17)
print(result)
```

</div>

---

## שאלה 4: איחוד כמויות בלי שינוי המקור (23 נקודות)

קראו את התוכנית וכתבו את הפלט המדויק, כולל סדר השורות והרווחים.

נמקו את שינויי המשתנים.

אם תבחרו בטבלת מעקב, בנו אותה בעצמכם.

כל הנתונים והפעולות מופיעים בקוד.

קלט הנדרש לתוכנית, אם ישנו, מוצג בנפרד.

<div dir="ltr">

```python
def combine_stock(current, incoming):
    result = current.copy()
    for product in incoming:
        if product in result:
            result[product] = result[product] + incoming[product]
        else:
            result[product] = incoming[product]
    return result

current = {'pens': 7, 'pads': 1}
incoming = {'pens': 4, 'clips': 11}
result = combine_stock(current, incoming)
print(result)
```

</div>

---

[כל המבחנים](../../README.md) | [לפתרון המלא](solution_A.md) | [רמזים ודרכי פתרון](guide_A.md)

</div>
