# פתרונות לדוגמה | הדפסה ופלט

כל פתרון הוא דרך אחת בלבד. השוו את ההתנהגות לקלט ולדרישות, לא את מבנה הקוד.

## 01. שלט תחנה: TRAIN

```python
print("TRAIN")
print("Destination:", "North")
```

דוגמה 1

פלט:

```text
TRAIN
Destination: North
```

---

## 02. שלט תחנה: BUS

```python
print("BUS")
print("Destination:", "East")
```

דוגמה 1

פלט:

```text
BUS
Destination: East
```

---

## 03. שלט תחנה: FLIGHT

```python
print("FLIGHT")
print("Destination:", "West")
```

דוגמה 1

פלט:

```text
FLIGHT
Destination: West
```

---

## 04. שלט תחנה: FERRY

```python
print("FERRY")
print("Destination:", "South")
```

דוגמה 1

פלט:

```text
FERRY
Destination: South
```

---

## 05. הצגת שלושה ערכים: TRAIN

```python
print("TRAIN", "A", 7)
print("READY")
```

דוגמה 1

פלט:

```text
TRAIN A 7
READY
```

---

## 06. הצגת שלושה ערכים: BUS

```python
print("BUS", "B", 12)
print("READY")
```

דוגמה 1

פלט:

```text
BUS B 12
READY
```

---

## 07. הצגת שלושה ערכים: FLIGHT

```python
print("FLIGHT", "C", 24)
print("READY")
```

דוגמה 1

פלט:

```text
FLIGHT C 24
READY
```

---

## 08. הצגת שלושה ערכים: FERRY

```python
print("FERRY", "D", 35)
print("READY")
```

דוגמה 1

פלט:

```text
FERRY D 35
READY
```

---

## 09. חיבור חלקי הודעה: TRAIN

```python
print("TRAIN:", end=" ")
print(7)
print("END")
```

דוגמה 1

פלט:

```text
TRAIN: 7
END
```

---

## 10. חיבור חלקי הודעה: BUS

```python
print("BUS:", end=" ")
print(12)
print("END")
```

דוגמה 1

פלט:

```text
BUS: 12
END
```

---

## 11. חיבור חלקי הודעה: FLIGHT

```python
print("FLIGHT:", end=" ")
print(24)
print("END")
```

דוגמה 1

פלט:

```text
FLIGHT: 24
END
```

---

## 12. חיבור חלקי הודעה: FERRY

```python
print("FERRY:", end=" ")
print(35)
print("END")
```

דוגמה 1

פלט:

```text
FERRY: 35
END
```

---

## 13. קוד זיהוי: TRAIN

```python
print("A", 7, 9, sep="-")
```

דוגמה 1

פלט:

```text
A-7-9
```

---

## 14. קוד זיהוי: BUS

```python
print("B", 12, 14, sep="/")
```

דוגמה 1

פלט:

```text
B/12/14
```

---

## 15. קוד זיהוי: FLIGHT

```python
print("C", 24, 26, sep="|")
```

דוגמה 1

פלט:

```text
C|24|26
```

---

## 16. קוד זיהוי: FERRY

```python
print("D", 35, 37, sep=":")
```

דוגמה 1

פלט:

```text
D:35:37
```

---

## 17. דוח דו-שורי: TRAIN

```python
print("TRAIN", "North", sep=" | ")
print("ID=", end="")
print(7)
```

דוגמה 1

פלט:

```text
TRAIN | North
ID=7
```

---

## 18. דוח דו-שורי: BUS

```python
print("BUS", "East", sep=" | ")
print("ID=", end="")
print(12)
```

דוגמה 1

פלט:

```text
BUS | East
ID=12
```

---

## 19. דוח דו-שורי: FLIGHT

```python
print("FLIGHT", "West", sep=" | ")
print("ID=", end="")
print(24)
```

דוגמה 1

פלט:

```text
FLIGHT | West
ID=24
```

---

## 20. דוח דו-שורי: FERRY

```python
print("FERRY", "South", sep=" | ")
print("ID=", end="")
print(35)
```

דוגמה 1

פלט:

```text
FERRY | South
ID=35
```

---

## 21. פס טעינה: TRAIN

```python
print("TRAIN")
print("*", end="")
print("*", end="")
print("*", end="")
print("*", end=" ")
print("DONE")
```

דוגמה 1

פלט:

```text
TRAIN
**** DONE
```

---

## 22. פס טעינה: BUS

```python
print("BUS")
print("#", end="")
print("#", end="")
print("#", end="")
print("#", end=" ")
print("DONE")
```

דוגמה 1

פלט:

```text
BUS
#### DONE
```

---

## 23. פס טעינה: FLIGHT

```python
print("FLIGHT")
print("+", end="")
print("+", end="")
print("+", end="")
print("+", end=" ")
print("DONE")
```

דוגמה 1

פלט:

```text
FLIGHT
++++ DONE
```

---

## 24. פס טעינה: FERRY

```python
print("FERRY")
print("=", end="")
print("=", end="")
print("=", end="")
print("=", end=" ")
print("DONE")
```

דוגמה 1

פלט:

```text
FERRY
==== DONE
```

---

## 25. כרטיס עם רווח: TRAIN

```python
print("TRAIN")
print()
print("Name:", "North")
print("Code: ", end="")
print("A", end="")
print(7)
```

דוגמה 1

פלט:

```text
TRAIN

Name: North
Code: A7
```

---

## 26. כרטיס עם רווח: BUS

```python
print("BUS")
print()
print("Name:", "East")
print("Code: ", end="")
print("B", end="")
print(12)
```

דוגמה 1

פלט:

```text
BUS

Name: East
Code: B12
```

---

## 27. כרטיס עם רווח: FLIGHT

```python
print("FLIGHT")
print()
print("Name:", "West")
print("Code: ", end="")
print("C", end="")
print(24)
```

דוגמה 1

פלט:

```text
FLIGHT

Name: West
Code: C24
```

---

## 28. כרטיס עם רווח: FERRY

```python
print("FERRY")
print()
print("Name:", "South")
print("Code: ", end="")
print("D", end="")
print(35)
```

דוגמה 1

פלט:

```text
FERRY

Name: South
Code: D35
```

---

## 29. טבלת טקסט: TRAIN

```python
print("TRAIN")
print("A", 7, 8, sep="|")
print("A", 9, 10, sep="|")
```

דוגמה 1

פלט:

```text
TRAIN
A|7|8
A|9|10
```

---

## 30. טבלת טקסט: BUS

```python
print("BUS")
print("B", 12, 13, sep="|")
print("B", 14, 15, sep="|")
```

דוגמה 1

פלט:

```text
BUS
B|12|13
B|14|15
```

---

## 31. טבלת טקסט: FLIGHT

```python
print("FLIGHT")
print("C", 24, 25, sep="|")
print("C", 26, 27, sep="|")
```

דוגמה 1

פלט:

```text
FLIGHT
C|24|25
C|26|27
```

---

## 32. טבלת טקסט: FERRY

```python
print("FERRY")
print("D", 35, 36, sep="|")
print("D", 37, 38, sep="|")
```

דוגמה 1

פלט:

```text
FERRY
D|35|36
D|37|38
```

---

## 33. מסך סטטוס משולב: TRAIN

```python
print("[", "TRAIN", "] ", sep="", end="")
print(7, 8, sep="-", end=" / ")
print("North")
print("STATUS:", "OK")
```

דוגמה 1

פלט:

```text
[TRAIN] 7-8 / North
STATUS: OK
```

---

## 34. מסך סטטוס משולב: BUS

```python
print("[", "BUS", "] ", sep="", end="")
print(12, 13, sep="-", end=" / ")
print("East")
print("STATUS:", "OK")
```

דוגמה 1

פלט:

```text
[BUS] 12-13 / East
STATUS: OK
```

---

## 35. מסך סטטוס משולב: FLIGHT

```python
print("[", "FLIGHT", "] ", sep="", end="")
print(24, 25, sep="-", end=" / ")
print("West")
print("STATUS:", "OK")
```

דוגמה 1

פלט:

```text
[FLIGHT] 24-25 / West
STATUS: OK
```

---

## 36. מסך סטטוס משולב: FERRY

```python
print("[", "FERRY", "] ", sep="", end="")
print(35, 36, sep="-", end=" / ")
print("South")
print("STATUS:", "OK")
```

דוגמה 1

פלט:

```text
[FERRY] 35-36 / South
STATUS: OK
```

---

## 37. דוח מסכם: TRAIN

```python
print("+", "TRAIN", "+", sep="=")
print("| ", end="")
print("A", 7, sep=":", end=" | ")
print("North", end=" |")
print()
print("+", "READY", "+", sep="-")
```

דוגמה 1

פלט:

```text
+=TRAIN=+
| A:7 | North |
+-READY-+
```

---

## 38. דוח מסכם: BUS

```python
print("+", "BUS", "+", sep="=")
print("| ", end="")
print("B", 12, sep=":", end=" | ")
print("East", end=" |")
print()
print("+", "READY", "+", sep="-")
```

דוגמה 1

פלט:

```text
+=BUS=+
| B:12 | East |
+-READY-+
```

---

## 39. דוח מסכם: FLIGHT

```python
print("+", "FLIGHT", "+", sep="=")
print("| ", end="")
print("C", 24, sep=":", end=" | ")
print("West", end=" |")
print()
print("+", "READY", "+", sep="-")
```

דוגמה 1

פלט:

```text
+=FLIGHT=+
| C:24 | West |
+-READY-+
```

---

## 40. דוח מסכם: FERRY

```python
print("+", "FERRY", "+", sep="=")
print("| ", end="")
print("D", 35, sep=":", end=" | ")
print("South", end=" |")
print()
print("+", "READY", "+", sep="-")
```

דוגמה 1

פלט:

```text
+=FERRY=+
| D:35 | South |
+-READY-+
```
