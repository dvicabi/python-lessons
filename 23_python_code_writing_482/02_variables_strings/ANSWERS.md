# פתרונות לדוגמה | משתנים ומחרוזות

כל פתרון הוא דרך אחת בלבד.

השוו את ההתנהגות לקלט ולדרישות, לא את מבנה הקוד.

## 01. כרטיס תלמיד: Dana

**קוד הפתרון:**

```python
name = "Dana"
age = 15
course = "Math"
print("Name:", name)
print("Age:", age)
print("Course:", course)
```

**דוגמה 1**

**פלט:**

```text
Name: Dana
Age: 15
Course: Math
```

---

## 02. כרטיס תלמיד: Noam

**קוד הפתרון:**

```python
name = "Noam"
age = 16
course = "Python"
print("Name:", name)
print("Age:", age)
print("Course:", course)
```

**דוגמה 1**

**פלט:**

```text
Name: Noam
Age: 16
Course: Python
```

---

## 03. כרטיס תלמיד: Yael

**קוד הפתרון:**

```python
name = "Yael"
age = 14
course = "Art"
print("Name:", name)
print("Age:", age)
print("Course:", course)
```

**דוגמה 1**

**פלט:**

```text
Name: Yael
Age: 14
Course: Art
```

---

## 04. כרטיס תלמיד: Amit

**קוד הפתרון:**

```python
name = "Amit"
age = 17
course = "Science"
print("Name:", name)
print("Age:", age)
print("Course:", course)
```

**דוגמה 1**

**פלט:**

```text
Name: Amit
Age: 17
Course: Science
```

---

## 05. שם מלא וקוד

**קוד הפתרון:**

```python
first = "Dana"
last = "Math"
code = 15
full_name = first + " " + last
print(full_name)
print("Code:", code)
```

**דוגמה 1**

**פלט:**

```text
Dana Math
Code: 15
```

---

## 06. שם מלא וקוד

**קוד הפתרון:**

```python
first = "Noam"
last = "Python"
code = 16
full_name = first + " " + last
print(full_name)
print("Code:", code)
```

**דוגמה 1**

**פלט:**

```text
Noam Python
Code: 16
```

---

## 07. שם מלא וקוד

**קוד הפתרון:**

```python
first = "Yael"
last = "Art"
code = 14
full_name = first + " " + last
print(full_name)
print("Code:", code)
```

**דוגמה 1**

**פלט:**

```text
Yael Art
Code: 14
```

---

## 08. שם מלא וקוד

**קוד הפתרון:**

```python
first = "Amit"
last = "Science"
code = 17
full_name = first + " " + last
print(full_name)
print("Code:", code)
```

**דוגמה 1**

**פלט:**

```text
Amit Science
Code: 17
```

---

## 09. עדכון ציון

**קוד הפתרון:**

```python
grade = 82
old = grade
print("Before:", old)
grade = grade + 5
print("After:", grade)
print("Change:", grade - old)
```

**דוגמה 1**

**פלט:**

```text
Before: 82
After: 87
Change: 5
```

---

## 10. עדכון ציון

**קוד הפתרון:**

```python
grade = 91
old = grade
print("Before:", old)
grade = grade + 3
print("After:", grade)
print("Change:", grade - old)
```

**דוגמה 1**

**פלט:**

```text
Before: 91
After: 94
Change: 3
```

---

## 11. עדכון ציון

**קוד הפתרון:**

```python
grade = 76
old = grade
print("Before:", old)
grade = grade + 8
print("After:", grade)
print("Change:", grade - old)
```

**דוגמה 1**

**פלט:**

```text
Before: 76
After: 84
Change: 8
```

---

## 12. עדכון ציון

**קוד הפתרון:**

```python
grade = 88
old = grade
print("Before:", old)
grade = grade + 2
print("After:", grade)
print("Change:", grade - old)
```

**דוגמה 1**

**פלט:**

```text
Before: 88
After: 90
Change: 2
```

---

## 13. החלפה בין משתנים

**קוד הפתרון:**

```python
left = 15
right = 82
print(left, right)
temp = left
left = right
right = temp
print(left, right)
```

**דוגמה 1**

**פלט:**

```text
15 82
82 15
```

---

## 14. החלפה בין משתנים

**קוד הפתרון:**

```python
left = 16
right = 91
print(left, right)
temp = left
left = right
right = temp
print(left, right)
```

**דוגמה 1**

**פלט:**

```text
16 91
91 16
```

---

## 15. החלפה בין משתנים

**קוד הפתרון:**

```python
left = 14
right = 76
print(left, right)
temp = left
left = right
right = temp
print(left, right)
```

**דוגמה 1**

**פלט:**

```text
14 76
76 14
```

---

## 16. החלפה בין משתנים

**קוד הפתרון:**

```python
left = 17
right = 88
print(left, right)
temp = left
left = right
right = temp
print(left, right)
```

**דוגמה 1**

**פלט:**

```text
17 88
88 17
```

---

## 17. תווית משתמש

**קוד הפתרון:**

```python
username = input()
department = input()
tag = username + "@" + department
print(tag)
print("Length:", len(tag))
```

**דוגמה 1: קלט**

```text
Dana
Math
```

**פלט:**

```text
Dana@Math
Length: 9
```

**דוגמה 2: קלט**

```text
Al
IT
```

**פלט:**

```text
Al@IT
Length: 5
```

---

## 18. כתובת פנימית

**קוד הפתרון:**

```python
department = input()
name = input()
print(department + "/" + name)
print(len(department), len(name))
```

**דוגמה 1: קלט**

```text
IT
Noam
```

**פלט:**

```text
IT/Noam
2 4
```

**דוגמה 2: קלט**

```text
A
B
```

**פלט:**

```text
A/B
1 1
```

---

## 19. תגית בסוגריים

**קוד הפתרון:**

```python
name = input()
code = input()
tag = "[" + code + "] " + name
print(tag)
print(len(tag))
```

**דוגמה 1: קלט**

```text
Dana
09
```

**פלט:**

```text
[09] Dana
9
```

**דוגמה 2: קלט**

```text
Al
X
```

**פלט:**

```text
[X] Al
6
```

---

## 20. כתובת תחנה

**קוד הפתרון:**

```python
city = input()
station = input()
code = input()
address = city + ":" + station + "#" + code
print(address)
print(len(address), len(code))
```

**דוגמה 1: קלט**

```text
Haifa
North
07
```

**פלט:**

```text
Haifa:North#07
14 2
```

**דוגמה 2: קלט**

```text
A
B
123
```

**פלט:**

```text
A:B#123
7 3
```

---

## 21. שכפול מחרוזת

**קוד הפתרון:**

```python
symbol = input()
count = int(input())
line = symbol * count
print("|" + line + "|")
print(len(line))
```

**דוגמה 1: קלט**

```text
D
5
```

**פלט:**

```text
|DDDDD|
5
```

**דוגמה 2: קלט**

```text
#
4
```

**פלט:**

```text
|####|
4
```

---

## 22. שני פסי טעינה

**קוד הפתרון:**

```python
symbol = input()
count = int(input())
first = symbol * count
second = symbol * (count * 2)
print(first, len(first), sep=":")
print(second, len(second), sep=":")
```

**דוגמה 1: קלט**

```text
*
3
```

**פלט:**

```text
***:3
******:6
```

**דוגמה 2: קלט**

```text
+
1
```

**פלט:**

```text
+:1
++:2
```

---

## 23. מסגרת מחוזקת

**קוד הפתרון:**

```python
symbol = input()
count = int(input())
word = input()
border = symbol * count
line = border + word + border
print(line)
print(len(line))
```

**דוגמה 1: קלט**

```text
#
2
OK
```

**פלט:**

```text
##OK##
6
```

**דוגמה 2: קלט**

```text
=
3
Go
```

**פלט:**

```text
===Go===
8
```

---

## 24. פסים עם מפריד

**קוד הפתרון:**

```python
symbol = input()
a = int(input())
b = int(input())
line = symbol * a + "|" + symbol * b
print(line)
print(len(line))
```

**דוגמה 1: קלט**

```text
-
2
5
```

**פלט:**

```text
--|-----
8
```

**דוגמה 2: קלט**

```text
*
1
2
```

**פלט:**

```text
*|**
4
```

---

## 25. גישה לתווים

**קוד הפתרון:**

```python
word = input()
last = len(word) - 1
print(word[0], word[1], word[last])
print(len(word))
```

**דוגמה 1: קלט**

```text
Math
```

**פלט:**

```text
M a h
4
```

**דוגמה 2: קלט**

```text
ABC
```

**פלט:**

```text
A B C
3
```

---

## 26. תו אמצעי

**קוד הפתרון:**

```python
word = input()
length = len(word)
mid = length // 2
print(word[mid], mid)
```

**דוגמה 1: קלט**

```text
PythonX
```

**פלט:**

```text
h 3
```

**דוגמה 2: קלט**

```text
ABCDE
```

**פלט:**

```text
C 2
```

---

## 27. צופן קצוות

**קוד הפתרון:**

```python
first = input()
second = input()
last = len(first) - 1
code = first[last] + second[0] + "-" + first[0]
print(code)
```

**דוגמה 1: קלט**

```text
Math
Code
```

**פלט:**

```text
hC-M
```

**דוגמה 2: קלט**

```text
AB
XY
```

**פלט:**

```text
BX-A
```

---

## 28. מיקומי תווים

**קוד הפתרון:**

```python
word = input()
last = len(word) - 1
print(word[last], word[last - 1], word[0], word[1])
print(len(word))
```

**דוגמה 1: קלט**

```text
Science
```

**פלט:**

```text
e c S c
7
```

**דוגמה 2: קלט**

```text
ABCD
```

**פלט:**

```text
D C A B
4
```

---

## 29. שמירת צילום מצב

**קוד הפתרון:**

```python
label = "Math"
points = 82
old_label = label
old_points = points
label = label + "-NEW"
points += 5
print(old_label, old_points)
print(label, points)
```

**דוגמה 1**

**פלט:**

```text
Math 82
Math-NEW 87
```

---

## 30. שמירת צילום מצב

**קוד הפתרון:**

```python
label = "Python"
points = 91
old_label = label
old_points = points
label = label + "-NEW"
points += 3
print(old_label, old_points)
print(label, points)
```

**דוגמה 1**

**פלט:**

```text
Python 91
Python-NEW 94
```

---

## 31. שמירת צילום מצב

**קוד הפתרון:**

```python
label = "Art"
points = 76
old_label = label
old_points = points
label = label + "-NEW"
points += 8
print(old_label, old_points)
print(label, points)
```

**דוגמה 1**

**פלט:**

```text
Art 76
Art-NEW 84
```

---

## 32. שמירת צילום מצב

**קוד הפתרון:**

```python
label = "Science"
points = 88
old_label = label
old_points = points
label = label + "-NEW"
points += 2
print(old_label, old_points)
print(label, points)
```

**דוגמה 1**

**פלט:**

```text
Science 88
Science-NEW 90
```

---

## 33. שלוש תחנות

**קוד הפתרון:**

```python
a = "Dana"
b = "Math"
c = "END"
print(a, b, c)
temp = c
c = b
b = a
a = temp
print(a, b, c)
```

**דוגמה 1**

**פלט:**

```text
Dana Math END
END Dana Math
```

---

## 34. שלוש תחנות

**קוד הפתרון:**

```python
a = "Noam"
b = "Python"
c = "END"
print(a, b, c)
temp = c
c = b
b = a
a = temp
print(a, b, c)
```

**דוגמה 1**

**פלט:**

```text
Noam Python END
END Noam Python
```

---

## 35. שלוש תחנות

**קוד הפתרון:**

```python
a = "Yael"
b = "Art"
c = "END"
print(a, b, c)
temp = c
c = b
b = a
a = temp
print(a, b, c)
```

**דוגמה 1**

**פלט:**

```text
Yael Art END
END Yael Art
```

---

## 36. שלוש תחנות

**קוד הפתרון:**

```python
a = "Amit"
b = "Science"
c = "END"
print(a, b, c)
temp = c
c = b
b = a
a = temp
print(a, b, c)
```

**דוגמה 1**

**פלט:**

```text
Amit Science END
END Amit Science
```

---

## 37. תעודת זיהוי מורכבת

**קוד הפתרון:**

```python
name = input()
course = input()
identity = input()
last = len(course) - 1
code = name[0] + course[last] + "-" + identity
print("Code:", code)
print(course, name, len(code))
```

**דוגמה 1: קלט**

```text
Dana
Math
15
```

**פלט:**

```text
Code: Dh-15
Math Dana 5
```

**דוגמה 2: קלט**

```text
Or
CS
007
```

**פלט:**

```text
Code: OS-007
CS Or 6
```

---

## 38. קוד מחלקה ותלמיד

**קוד הפתרון:**

```python
department = input()
name = input()
identity = input()
last = len(name) - 1
code = department[0] + department[1] + ":" + name[last] + identity
print(code)
print(len(code))
```

**דוגמה 1: קלט**

```text
Python
Noam
17
```

**פלט:**

```text
Py:m17
6
```

**דוגמה 2: קלט**

```text
IT
Al
007
```

**פלט:**

```text
IT:l007
7
```

---

## 39. תווית דו צדדית

**קוד הפתרון:**

```python
word = input()
symbol = input()
last = len(word) - 1
label = word[0] + symbol + word + symbol + word[last]
print(label)
print(last)
```

**דוגמה 1: קלט**

```text
Code
*
```

**פלט:**

```text
C*Code*e
3
```

**דוגמה 2: קלט**

```text
AB
-
```

**פלט:**

```text
A-AB-B
1
```

---

## 40. מזהה משני שמות

**קוד הפתרון:**

```python
first = input()
second = input()
identity = input()
code = first[1] + second[1] + "-" + identity
print(code)
print(len(first) + len(second))
```

**דוגמה 1: קלט**

```text
Amit
Science
17
```

**פלט:**

```text
mc-17
11
```

**דוגמה 2: קלט**

```text
Or
CS
007
```

**פלט:**

```text
rS-007
4
```

---

[חזרה לתרגילים](README.md) · [חזרה למאגר](../README.md)
