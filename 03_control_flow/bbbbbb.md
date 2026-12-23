```pyton
x = 1
y = 14

while x < 11:
    if (x + y) % 3 == 0:
        y -= x

        if y < 8:
            x += 3
        else:
            x += 2
    else:
        y += 1
        x += 1

    if y % 2 == 0:
        print(x + y, end=" ")
    else:
        print(y - x, end=" ")

```
