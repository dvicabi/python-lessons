# -*- coding: utf-8 -*-
# תרגיל 17 | אקדמיה · מילונים והפניות | הפניות לאותו ערך בתוך מילון
# מה הפלט המדויק? חשבו לפני הרצה.
# עקבו אחרי catalog, alias, backup והקשרים בין הרשימות.

catalog = {"a": [2, 5], "b": [4]}
alias = catalog["a"]
backup = catalog.copy()
for key in ("a", "b", "a"):
    current = catalog[key]
    if current[0] % 2 == 0:
        current.append(len(current))
        current[0] += 1
    else:
        catalog[key] = current + [current[0] - 1]
    print(key, current, catalog[key])
print("FINAL", catalog, alias, backup)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# a [3, 5, 2] [3, 5, 2]
# b [5, 1] [5, 1]
# a [3, 5, 2] [3, 5, 2, 2]
# FINAL {'a': [3, 5, 2, 2], 'b': [5, 1]} [3, 5, 2] {'a': [3, 5, 2], 'b': [5, 1]}
# <<< END EXPECTED OUTPUT
