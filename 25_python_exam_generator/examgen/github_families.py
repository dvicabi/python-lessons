"""Additional, independently authored families for GitHub-only assessments.

No code from units 20, 23, or 24 is copied or selected.
"""
from .catalog import family

def school_item(rng, mode, design):
    n = rng.randint(5, 9)
    start = rng.randint(2, 6)
    cut = rng.randint(2, 5)
    values = [rng.randint(-5, 12) for _ in range(n)]
    if design == "range":
        setup = f"n = {n}\ntotal = {start}\ncount = 0"
        loop = "for i in range(1, n + 1):"
        value = "i"
        items = range(1, n+1)
        tail = ""
        task = f"נתונים n={n}, total={start} ו־count=0. עברו על המספרים 1 עד n כולל."
    elif design == "while":
        setup = f"n = {n}\ni = 1\ntotal = {start}\ncount = 0"
        loop = "while i <= n:"
        value = "i"
        items = range(1,n+1)
        tail = "\n    i += 1"
        task = f"נתונים n={n}, total={start} ו־count=0. עברו באמצעות while על המספרים 1 עד n כולל."
    elif design == "list":
        setup = f"values = {values!r}\ntotal = {start}\ncount = 0"
        loop = "for value in values:"
        value = "value"
        items = values
        tail = ""
        task = f"נתונה הרשימה values={values!r}, total={start} ו־count=0. עברו על כל ערך ברשימה לפי הסדר."
    else:
        raise ValueError(design)
    if mode == 0:
        body = f"""
    if {value} % 2 == 0:
        total += {value}
        if total % 3 == 0:
            count += 1
    else:
        total -= 1
    if total < {cut}:
        total += {cut}"""
        total, count = start, 0
        for x in items:
            if x % 2 == 0:
                total += x
                if total % 3 == 0:
                    count += 1
            else:
                total -= 1
            if total < cut:
                total += cut
        rules = f"אם הערך זוגי, הוסיפו אותו ל־total, ואם total החדש מתחלק ב־3 הגדילו count באחת. אם הערך אי זוגי הפחיתו 1 מ־total. אחרי הטיפול, בלי קשר לענף, אם total קטן מ־{cut} הוסיפו לו {cut}."
        title = "מונה בקרה לאחר עדכון"
        explanation = "הבדיקה הפנימית משתמשת ב־total המעודכן. הבדיקה השנייה עצמאית מהענף הראשון ולכן נבדקת בכל איטרציה."
        hints = ["סמנו את סדר שתי הבדיקות בכל איטרציה.", "הבדיקה הפנימית מופעלת רק בענף הזוגי.", "אחרי הענף הראשון חשבו את total החדש ורק אז בדקו את הסף."]
        mistakes = ["הפיכת ה־if האחרון ל־elif מבטלת את הבדיקה העצמאית.", "בדיקת total לפני העדכון במקום אחריו."]
        alternative = ["אפשר לשמור משתנה עזר של זוגיות הערך בתחילת כל איטרציה, ולהשתמש בו לבחירת הענף, בלי לשנות את סדר הבדיקות."]
    else:
        body = f"""
    if {value} >= {cut}:
        count += 1
        if count % 2 == 1:
            total += {value}
        else:
            total -= {value}
    if {value} % 3 == 0:
        total += count"""
        total, count = start, 0
        for x in items:
            if x >= cut:
                count += 1
                total += x if count % 2 else -x
            if x % 3 == 0:
                total += count
        rules = f"אם הערך לפחות {cut}, הגדילו count באחת. אם count החדש אי זוגי הוסיפו את הערך ל־total, אחרת הפחיתו אותו. בנפרד, אם הערך מתחלק ב־3, הוסיפו ל־total את count העדכני."
        title = "ספירה מצטברת ושינוי סימן"
        explanation = "הסימן נקבע לפי מספר הערכים שעברו את הסף, לא לפי מיקומם. התנאי השני נבדק גם כאשר הראשון לא התקיים."
        hints = ["רשמו total ו־count בטורים נפרדים.", "בדקו האם count משתנה לפני בדיקת זוגיותו.", "אם שני התנאים החיצוניים מתקיימים, חשבו את שתי התרומות."]
        mistakes = ["שימוש בזוגיות האינדקס במקום count.", "חיבור count רק בתוך התנאי הראשון."]
        alternative = ["אפשר לחשב תחילה משתנה contribution שמתחיל באפס ומתעדכן בתוך התנאי הראשון, להוסיף אותו ל־total, ורק אז לבצע את בדיקת ההתחלקות."]
    return dict(title=title, context=task+"\n\n"+rules+"\n\nהדפיסו בסיום total ולאחריו count באותה שורה. אין להשתמש ב־break או continue.",
        code=setup+"\n"+loop+body+tail+"\nprint(total, count)",
        answer=f"{total} {count}\n", explanation=explanation, hints=hints, mistakes=mistakes,
        alternatives=alternative, tests=[("final state", f"assert total == {total}\nassert count == {count}")])

@family("github_for_control_a", "for", ["conditions","variables","arithmetic","output"], 4, 14)
def for_a(rng):
    return school_item(rng, 0, "range")

@family("github_for_control_b", "for", ["conditions","variables","arithmetic","output"], 4, 14)
def for_b(rng):
    return school_item(rng, 1, "range")

@family("github_while_control_a", "while", ["conditions","variables","arithmetic","output"], 4, 14)
def while_a(rng):
    return school_item(rng, 0, "while")

@family("github_while_control_b", "while", ["conditions","variables","arithmetic","output"], 4, 14)
def while_b(rng):
    return school_item(rng, 1, "while")

@family("github_lists_control_a", "lists", ["for","conditions","variables","arithmetic","output"], 4, 14)
def list_a(rng):
    return school_item(rng, 0, "list")

@family("github_lists_control_b", "lists", ["for","conditions","variables","arithmetic","output"], 4, 14)
def list_b(rng):
    return school_item(rng, 1, "list")


# Academic exam: six signatures in four questions, 20/15/35/30 points.
# The contracts and assertions below are independent of the existing exam bank.
ACADEMIC = {
    "recursion": ["academic_prefix_crossings", "academic_recursive_signed_runs"],
    "strings": ["academic_word_checksum", "academic_mask_alternating_words"],
    "matrices": ["academic_land_perimeter", "academic_hourglass"],
    "dicts": ["academic_lab_sessions", "academic_resource_quota"],
}

def academic_item(title, prompt, starter, code, tests, explanation, hints, mistakes, alternative, rubric):
    return dict(title=title, context=prompt, setup=starter, code=code, answer=explanation,
        check_stdout=False, explanation=explanation, hints=hints, mistakes=mistakes,
        alternatives=[alternative], rubric=[{"criterion": name, "weight": weight} for name, weight in rubric],
        tests=tests)

@family("academic_prefix_crossings", "recursion", ["lists","conditions","arithmetic","functions","variables"], 4, 23, ("write",))
def prefix_crossings(rng):
    threshold=rng.randint(2, 7)
    values=[threshold+1, -2, 3, -threshold-4, threshold+5]
    acc=0; count=0
    for value in values:
        acc+=value
        count+=int(acc>threshold)
    return academic_item("רקורסיה: קידומות החורגות מסף",
        f"כתבו פונקציה count_prefix_excess המקבלת רשימת מספרים שלמים וסף שלם. קידומת היא מקטע לא ריק שמתחיל באינדקס 0. החזירו את מספר הקידומות שסכום איבריהן גדול ממש מהסף. הרשימה עשויה לכלול מספרים שליליים. אין לשנות את הקלט.\n\nחובה להשתמש ברקורסיה בלבד, ללא לולאות, חיתוך רשימות או sum. נדרש זמן O(n).\n\nדוגמה: עבור values={values!r} ו־limit={threshold}, התוצאה {count}. רשימה ריקה מחזירה 0.",
        "def count_prefix_excess(values, limit):\n    pass",
        """def count_prefix_excess(values, limit):
    def scan(i, total):
        if i == len(values):
            return 0
        total += values[i]
        return int(total > limit) + scan(i + 1, total)
    return scan(0, 0)
""",
        [("example",f"assert count_prefix_excess({values!r}, {threshold}) == {count}"),
         ("boundaries","assert count_prefix_excess([], -1) == 0\nassert count_prefix_excess([2, -2, 3], 2) == 1\nassert count_prefix_excess([0,0], -1) == 2")],
        "מעבירים סכום קידומת מצטבר לכל קריאה. בודקים את הקידומת לאחר הוספת האיבר הנוכחי, ולכן אין סריקות חוזרות.",
        ["רק קידומות שמתחילות באפס נספרות.", "שמרו אינדקס וסכום מצטבר.", "הוסיפו את תרומת הקידומת החדשה לתוצאת הקריאה הבאה."],
        ["ספירת הקידומת הריקה.", "עצירה כשסכום עובר את הסף למרות שייתכנו ירידות.", "שימוש ב־sum בכל קריאה."],
        "אפשר להעביר גם מונה מצטבר ולעדכן אותו בכל צעד במקום לחבר בזמן החזרה מהקריאות.",
        [("תנאי עצירה",20),("עדכון הקידומת",35),("ספירה נכונה",30),("סיבוכיות ומקרי קצה",15)])

@family("academic_recursive_signed_runs", "recursion", ["lists","conditions","arithmetic","functions","variables"], 4, 23, ("write",))
def signed_runs(rng):
    length=rng.randint(2,4)
    values=[1]*length+[-3]*length+[0,-2,-4]
    expected=max(length,2)
    return academic_item("רקורסיה: מקטע בעל סימן אחיד",
        f"כתבו longest_signed_run המקבלת רשימת מספרים שלמים. החזירו את אורך המקטע הרציף הארוך ביותר שכל ערכיו חיוביים ממש או שליליים ממש. אפס קוטע מקטע. שינוי סימן מתחיל מקטע חדש. עבור רשימה ריקה או המכילה אפסים בלבד מחזירים 0.\n\nחובה פתרון רקורסיבי בזמן O(n), ללא לולאות, חיתוך או יצירת רשימה חדשה.\n\nדוגמה: longest_signed_run({values!r}) מחזירה {expected}.",
        "def longest_signed_run(values):\n    pass",
        """def longest_signed_run(values):
    def scan(i, sign, run, best):
        if i == len(values):
            return best
        v = values[i]
        if v == 0:
            return scan(i + 1, 0, 0, best)
        new_sign = 1 if v > 0 else -1
        if sign == new_sign:
            run += 1
        else:
            run = 1
        if run > best:
            best = run
        return scan(i + 1, new_sign, run, best)
    return scan(0, 0, 0, 0)
""",
        [("example",f"assert longest_signed_run({values!r}) == {expected}"),
         ("boundaries","assert longest_signed_run([]) == 0\nassert longest_signed_run([0,0]) == 0\nassert longest_signed_run([-1,-2,1,2,3]) == 3\nassert longest_signed_run([-1,0,-2]) == 1")],
        "הרקורסיה שומרת סימן אחרון, אורך רצף נוכחי ושיא. אפס מאפס רק את הרצף ולא את השיא.",
        ["מקטע שלילי מתאים בדיוק כמו חיובי.", "שמרו את הסימן ולא את הערך הקודם.", "אפס מאפס את אורך הרצף, ושינוי סימן מתחיל אורך 1."],
        ["שימוש ב־abs שמאחד סימנים שונים.", "החזרת אורך הרצף האחרון במקום השיא.", "ספירת אפס."],
        "אפשר להחזיר מכל קריאה זוג של אורך הרצף בתחילת הסיומת והאורך המרבי בסיומת, תוך עיבוד הרשימה מהסוף.",
        [("בסיס רקורסיה",20),("טיפול באפס ובסימן",40),("שיא",25),("יעילות",15)])

@family("academic_word_checksum", "strings", ["functions","for","conditions","arithmetic","variables"], 3, 17, ("write",))
def word_checksum(rng):
    divisor=rng.randint(2,5)
    text="cat AB de! long 123 Z"
    words=["cat","AB","de","long","Z"]
    expected=[w for w in words if sum(ord(c.lower())-ord("a")+1 for c in w)%divisor==0]
    return academic_item("מחרוזות: מילות ביקורת",
        f"כתבו checksum_words(text, divisor). מילה היא רצף מרבי של אותיות באנגלית בלבד. ערך הביקורת של מילה הוא סכום מיקומי אותיותיה באלפבית, A או a שווה 1 ועד Z או z שווה 26. החזירו רשימת מילים שערכן מתחלק ב־divisor ללא שארית, בצורתן המקורית ובסדר הופעתן. divisor מספר שלם חיובי. כל תו אחר הוא מפריד. חזרות נשמרות.\n\nאין להשתמש בביטויים רגולריים. אין להחזיר מילים ריקות. נדרש מעבר ליניארי בטקסט.\n\nדוגמה: checksum_words({text!r}, {divisor}) מחזירה {expected!r}.",
        "def checksum_words(text, divisor):\n    pass",
        """def checksum_words(text, divisor):
    result = []
    start = 0
    total = 0
    for i in range(len(text) + 1):
        if i < len(text) and ('a' <= text[i] <= 'z' or 'A' <= text[i] <= 'Z'):
            total += ord(text[i].lower()) - ord('a') + 1
        else:
            if i > start and total % divisor == 0:
                result.append(text[start:i])
            start = i + 1
            total = 0
    return result
""",
        [("example",f"assert checksum_words({text!r}, {divisor}) == {expected!r}"),
         ("boundaries","assert checksum_words('', 1) == []\nassert checksum_words('A-a,bb', 2) == ['bb']\nassert checksum_words('A-a', 1) == ['A','a']")],
        "מזהים גבולות מילה ומחשבים סכום אותיות במהלך הסריקה. רק במפריד או בסוף הטקסט בודקים התחלקות.",
        ["הגדירו גבול מילה לפי אותיות ASCII.", "צברו סכום לכל רצף והתחילו מחדש במפריד.", "טפלו גם במילה שמסתיימת בקצה הטקסט."],
        ["פיצול לפי רווחים בלבד.", "המרת המילים המוחזרות לקטנות.", "שימוש בערך ord ללא הפחתת בסיס האות."],
        "אפשר לבנות תחילה רשימת מילים באמצעות סריקה והפרדת אותיות, ואז לחשב את סכום המיקומים עבור כל מילה בנפרד.",
        [("זיהוי מילים",30),("סכום אותיות",35),("סינון וסדר",25),("מקרי קצה",10)])

@family("academic_mask_alternating_words", "strings", ["functions","for","conditions","arithmetic","variables"], 3, 17, ("write",))
def mask_alternating(rng):
    step=rng.randint(2,4)
    text="Abc, seven! XY"
    def expected(text):
        out=[]; index=0
        for ch in text:
            if "A"<=ch<="Z" or "a"<=ch<="z":
                index+=1
                out.append("*" if index%step==0 else ch)
            else:
                index=0;out.append(ch)
        return "".join(out)
    return academic_item("מחרוזות: הסתרת אות בכל מילה",
        f"כתבו mask_every_letter(text, step). בכל מילה (רצף מרבי של אותיות באנגלית) החליפו כל אות שמיקומה במילה מתחלק ב־step בכוכבית. המיקום הראשון הוא 1. כל מפריד נשמר בדיוק. step חיובי. אין לשנות אותיות אחרות או להשתמש בביטויים רגולריים.\n\nדוגמה: mask_every_letter({text!r}, {step}) מחזירה {expected(text)!r}. נדרש זמן ליניארי באורך הטקסט.",
        "def mask_every_letter(text, step):\n    pass",
        """def mask_every_letter(text, step):
    parts = []
    position = 0
    for char in text:
        if 'a' <= char <= 'z' or 'A' <= char <= 'Z':
            position += 1
            if position % step == 0:
                parts.append('*')
            else:
                parts.append(char)
        else:
            position = 0
            parts.append(char)
    return ''.join(parts)
""",
        [("example",f"assert mask_every_letter({text!r}, {step}) == {expected(text)!r}"),
         ("boundaries","assert mask_every_letter('', 2) == ''\nassert mask_every_letter('ABC-1de', 2) == 'A*C-1d*'\nassert mask_every_letter('a B', 1) == '* *'")],
        "מונה המיקום מתאפס בכל מפריד. לכל אות יש בדיוק תרומה אחת לפלט, ולכן האורך נשמר.",
        ["כל מילה מתחילה במיקום 1.", "שמרו מונה נפרד מאינדקס הטקסט.", "במפריד העתיקו את התו ואפסו את המונה."],
        ["המשך הספירה בין מילים.", "פיצול הטקסט שמאבד מפרידים.", "בדיקת אינדקס אפס במקום מיקום 1."],
        "אפשר לאתר את תחילת וסוף כל מילה, ולבנות את חלקיה באמצעות היסט יחסי מתחילתה לפני חיבור המפרידים המקוריים.",
        [("זיהוי גבולות",30),("מיקום נכון",35),("שמירת מפרידים",25),("מקרי קצה",10)])

@family("academic_land_perimeter", "matrices", ["functions","lists","nested_loops","for","conditions","arithmetic","variables","tuples"], 4, 38, ("write",))
def land_perimeter(rng):
    m=rng.randint(2,4)
    grid=[[1]*m,[1]+[0]*(m-1)]
    expected=2*(m+2)
    return academic_item("מטריצות: היקף אזורי פעילות",
        f"נתונה מטריצה מלבנית של אפסים ואחדות. אחד מייצג תא פעילות. צלע חשופה של תא פעילות היא צלע הגובלת באפס או מחוץ למטריצה. אלכסונים אינם צלעות.\n\nסעיף א (15 נקודות): כתבו exposed_edges(matrix, row, col). אם התא אינו תא פעילות החזירו 0, אחרת החזירו את מספר צלעותיו החשופות. row ו־col חוקיים.\n\nסעיף ב (20 נקודות): כתבו activity_perimeter(matrix). חובה להשתמש בסעיף א. החזירו זוג (total_edges, border_cells): סכום הצלעות החשופות ורשימת קואורדינטות של כל תאי הפעילות שלהם לפחות צלע חשופה, בסדר שורות ועמודות. אין לשנות את המטריצה. מטריצה ללא תאים מחזירה (0, []). נדרש O(rows*cols).\n\nדוגמה: עבור matrix={grid!r}, היקף הפעילות הוא {expected}.",
        "def exposed_edges(matrix, row, col):\n    pass\n\n\ndef activity_perimeter(matrix):\n    pass",
        """def exposed_edges(matrix, row, col):
    if matrix[row][col] == 0:
        return 0
    count = 0
    for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
        r, c = row + dr, col + dc
        if r < 0 or r >= len(matrix) or c < 0 or c >= len(matrix[0]):
            count += 1
        elif matrix[r][c] == 0:
            count += 1
    return count

def activity_perimeter(matrix):
    total = 0
    border = []
    for r in range(len(matrix)):
        for c in range(len(matrix[r])):
            exposed = exposed_edges(matrix, r, c)
            total += exposed
            if exposed:
                border.append((r, c))
    return total, border
""",
        [("example",f"assert activity_perimeter({grid!r}) == ({expected}, {[(0,c) for c in range(m)]+[(1,0)]!r})"),
         ("edges","assert exposed_edges([[1]], 0, 0) == 4\nassert exposed_edges([[0]], 0, 0) == 0\nassert activity_perimeter([]) == (0, [])\nassert activity_perimeter([[1,1],[1,1]]) == (8, [(0,0),(0,1),(1,0),(1,1)])")],
        "כל תא תורם צלע אחת לכל שכן מחוץ לאזור. סעיף ב מרכז את התרומות פעם אחת לכל תא, כולל קואורדינטות של תאים חשופים.",
        ["חשבו על ארבעה כיוונים בלבד.", "בדקו גבולות לפני גישה לשכן.", "זמנו את סעיף א לכל תא וחברו תרומות."],
        ["ספירת אלכסונים.", "אינדקס שלילי בפייתון.", "ספירת תאי גבול במקום צלעות."],
        "אפשר לבדוק ארבעה תנאים נפרדים במקום לולאת היסטים. בסעיף ב אפשר לצרף רק תאים שאינם אפס ולזמן את סעיף א עבורם.",
        [("סעיף א: טיפול בתא ובגבולות",25),("סעיף א: ספירת צלעות",18),("סעיף ב: זימון וסכימה",34),("סעיף ב: קואורדינטות וסדר",23)])

@family("academic_hourglass", "matrices", ["functions","lists","nested_loops","for","conditions","arithmetic","variables","tuples"], 4, 38, ("write",))
def hourglass(rng):
    value=rng.randint(2,9)
    mat=[[value,1,2],[3,4,5],[6,7,8]]
    expected=value+1+2+4+6+7+8
    return academic_item("מטריצות: שעון חול בעל סכום מרבי",
        f"שעון חול הוא שבעה תאים במבנה של 3 על 3: כל שלושת התאים בשורה העליונה והתחתונה ורק התא האמצעי בשורה האמצעית.\n\nסעיף א (15 נקודות): כתבו hourglass_sum(matrix, row, col), כאשר row ו־col מציינים את הפינה השמאלית העליונה. אם המבנה אינו נכנס במלואו או האינדקס שלילי, החזירו None. אחרת החזירו את סכום שבעת התאים.\n\nסעיף ב (20 נקודות): כתבו strongest_hourglasses(matrix). חובה להשתמש בסעיף א. החזירו זוג (best, positions) ובו הסכום המרבי ורשימת כל הפינות השמאליות העליונות המשיגות אותו בסדר הסריקה. אם אין מבנה חוקי החזירו (None, []). ערכים יכולים להיות שליליים ואין לשנות את הקלט.\n\nדוגמה: עבור {mat!r}, הסכום הוא {expected} והמיקום היחיד (0,0).",
        "def hourglass_sum(matrix, row, col):\n    pass\n\n\ndef strongest_hourglasses(matrix):\n    pass",
        """def hourglass_sum(matrix, row, col):
    if row < 0 or col < 0 or row + 2 >= len(matrix):
        return None
    if not matrix or col + 2 >= len(matrix[0]):
        return None
    total = matrix[row + 1][col + 1]
    for c in range(col, col + 3):
        total += matrix[row][c] + matrix[row + 2][c]
    return total

def strongest_hourglasses(matrix):
    best = None
    positions = []
    for r in range(len(matrix) - 2):
        for c in range(len(matrix[r]) - 2):
            score = hourglass_sum(matrix, r, c)
            if best is None or score > best:
                best = score
                positions = [(r,c)]
            elif score == best:
                positions.append((r,c))
    return best, positions
""",
        [("example",f"assert strongest_hourglasses({mat!r}) == ({expected}, [(0,0)])"),
         ("edges","assert hourglass_sum([[1]], 0, 0) is None\nassert hourglass_sum([[0]*3 for _ in range(3)], -1, 0) is None\nassert strongest_hourglasses([[-1]*4 for _ in range(3)]) == (-7, [(0,0),(0,1)])\nassert strongest_hourglasses([]) == (None, [])")],
        "בודקים את גבולות מבנה 3 על 3 לפני גישה. בסריקה הכוללת אתחול None מאפשר בחירת שיא גם כאשר כל הסכומים שליליים.",
        ["סמנו בדיוק שבעה תאים.", "הפינה חייבת להשאיר מקום לשתי שורות ושתי עמודות נוספות.", "עדכנו את רשימת השיאים רק לאחר השוואת הסכום."],
        ["סכימת כל תשעת התאים.", "התחלת שיא באפס.", "החזרת מיקום אחד בשוויון."],
        "אפשר לייצג את שבעת ההיסטים ברשימה קבועה ולסכום כל תא מתאים לאחר בדיקת גבולות. בסעיף ב אפשר לאסוף את כל הסכומים מסעיף א ולסנן שיאים במעבר נוסף.",
        [("סעיף א: גבולות",20),("סעיף א: סכימה נכונה",23),("סעיף ב: סריקה וזימון",30),("סעיף ב: שוויון ומקרה ריק",27)])

@family("academic_lab_sessions", "dicts", ["functions","lists","for","nested_loops","conditions","arithmetic","variables","tuples"], 4, 35, ("write",))
def lab_sessions(rng):
    budget=rng.randint(5,9)
    labs=[{"id":1,"name":"A","limit":budget},{"id":2,"name":"B","limit":2}]
    records=[{"lab_id":1,"student":"Dan","minutes":budget-1},{"lab_id":1,"student":"Dan","minutes":2},{"lab_id":2,"student":"Tal","minutes":2}]
    return academic_item("מילונים: חריגה מזמן מעבדה",
        f"נתונים labs, רשימת מילוני מעבדות עם id,name,limit (מגבלת דקות לתלמיד), ו־records, רשימת מילוני דיווחים עם lab_id,student,minutes (מספר חיובי). מזהי המעבדות ייחודיים וכל הדיווחים שייכים למעבדה קיימת.\n\nסעיף א (15 נקודות): כתבו lab_student_minutes(labs, records, lab_id). החזירו מילון משם תלמיד לסך הדקות שלו במעבדה. אם המעבדה לא קיימת החזירו None. סדר המפתחות לפי הופעה ראשונה בדיווחים.\n\nסעיף ב (15 נקודות): כתבו lab_overuse_report(labs, records). חובה להשתמש בסעיף א. החזירו מילון משם מעבדה לרשימת זוגות (student, excess), רק עבור תלמידים שעברו ממש את המגבלה. כל מעבדה תופיע גם אם אין בה חריגות. סדר התלמידים לפי סעיף א. אין לשנות את המאגרים.\n\nדוגמה: labs={labs!r}\n\nrecords={records!r}\n\nהתוצאה של סעיף ב היא {{'A': [('Dan', 1)], 'B': []}}.",
        "def lab_student_minutes(labs, records, lab_id):\n    pass\n\n\ndef lab_overuse_report(labs, records):\n    pass",
        """def lab_student_minutes(labs, records, lab_id):
    exists = False
    for lab in labs:
        if lab['id'] == lab_id:
            exists = True
    if not exists:
        return None
    totals = {}
    for record in records:
        if record['lab_id'] == lab_id:
            name = record['student']
            totals[name] = totals.get(name, 0) + record['minutes']
    return totals

def lab_overuse_report(labs, records):
    report = {}
    for lab in labs:
        totals = lab_student_minutes(labs, records, lab['id'])
        excessive = []
        for name in totals:
            if totals[name] > lab['limit']:
                excessive.append((name, totals[name] - lab['limit']))
        report[lab['name']] = excessive
    return report
""",
        [("example",f"assert lab_student_minutes({labs!r}, {records!r}, 1) == {{'Dan': {budget+1}}}\nassert lab_overuse_report({labs!r}, {records!r}) == {{'A':[('Dan',1)],'B':[]}}"),
         ("boundaries","assert lab_student_minutes([], [], 3) is None\nassert lab_overuse_report([{'id':1,'name':'X','limit':5}], []) == {'X':[]}\nassert lab_overuse_report([],[]) == {}")],
        "מצטברים דיווחים לכל תלמיד ומעבדה לפני בדיקת המגבלה, ולכן דיווחים חוזרים אינם נבדקים בנפרד.",
        ["קבצו דיווחים לפי שם תלמיד לאחר סינון מעבדה.", "הגבול עצמו אינו חריגה.", "זמנו את סעיף א לכל מעבדה גם אם אין דיווחים."],
        ["דריסת דיווח חוזר במקום חיבור.", "ספירת חריגה לכל דיווח בנפרד.", "השמטת מעבדה תקינה."],
        "אפשר לאסוף תחילה את שמות התלמידים לפי סדר הופעה, ולסכום את הדיווחים לכל שם בנפרד. הדרך שומרת על הסדר אך מבצעת יותר סריקות.",
        [("סעיף א: איתור וסינון",20),("סעיף א: צבירה",30),("סעיף ב: שימוש בעזר וסף",30),("סעיף ב: מבנה דוח",20)])

@family("academic_resource_quota", "dicts", ["functions","lists","for","nested_loops","conditions","arithmetic","variables","tuples"], 4, 35, ("write",))
def resource_quota(rng):
    capacity=rng.randint(4,8)
    rooms=[{"id":10,"name":"R","capacity":capacity},{"id":20,"name":"S","capacity":2}]
    sessions=[{"room_id":10,"day":1,"seats":capacity-1},{"room_id":10,"day":1,"seats":3},{"room_id":10,"day":2,"seats":1},{"room_id":20,"day":1,"seats":2}]
    return academic_item("מילונים: ביקורת עומס יומי",
        f"נתונים rooms (מילונים עם id,name,capacity) ו־sessions (מילונים עם room_id,day,seats). כל מזהה חדר ייחודי, כל הפגישות משויכות לחדר קיים, day מספר שלם חיובי ו־seats חיובי. כל הפגישות באותו יום נסכמות יחד לפי חוזה השאלה.\n\nסעיף א (15 נקודות): כתבו room_daily_totals(rooms,sessions,room_id). החזירו מילון מיום לסך המקומות המבוקשים בחדר באותו יום. חדר שאינו קיים מחזיר None. חדר ללא פגישות מחזיר מילון ריק.\n\nסעיף ב (15 נקודות): כתבו overloaded_room_days(rooms,sessions). חובה להשתמש בסעיף א. החזירו מילון משם חדר לרשימת זוגות (day, excess) עבור ימים שבהם סך הביקוש גדול מהקיבולת. סדר הימים לפי הופעתם הראשונה בדיווחים. כל חדר מופיע, כולל חדרים ללא חריגות. אין לשנות קלט.\n\nדוגמה: rooms={rooms!r}\n\nsessions={sessions!r}\n\nהתוצאה היא {{'R': [(1, 2)], 'S': []}}.",
        "def room_daily_totals(rooms, sessions, room_id):\n    pass\n\n\ndef overloaded_room_days(rooms, sessions):\n    pass",
        """def room_daily_totals(rooms, sessions, room_id):
    found = False
    for room in rooms:
        if room['id'] == room_id:
            found = True
    if not found:
        return None
    totals = {}
    for session in sessions:
        if session['room_id'] == room_id:
            day = session['day']
            totals[day] = totals.get(day, 0) + session['seats']
    return totals

def overloaded_room_days(rooms, sessions):
    report = {}
    for room in rooms:
        totals = room_daily_totals(rooms, sessions, room['id'])
        days = []
        for day in totals:
            if totals[day] > room['capacity']:
                days.append((day, totals[day] - room['capacity']))
        report[room['name']] = days
    return report
""",
        [("example",f"assert room_daily_totals({rooms!r},{sessions!r},10) == {{1:{capacity+2},2:1}}\nassert overloaded_room_days({rooms!r},{sessions!r}) == {{'R':[(1,2)],'S':[]}}"),
         ("boundaries","assert room_daily_totals([], [], 10) is None\nassert overloaded_room_days([],[]) == {}\nassert overloaded_room_days([{'id':1,'name':'X','capacity':4}],[]) == {'X':[]}")],
        "כל דיווח תורם לסכום של חדר ויום. החישוב אינו הערכת חפיפה בשעות, אלא סכימה יומית בהתאם לחוזה.",
        ["סננו לפי חדר לפני קיבוץ לימים.", "חברו את כל הדיווחים באותו יום.", "הפרידו בין ביקוש לבין כמות החריגה."],
        ["ספירת פגישות במקום מושבים.", "החזרת ביקוש מלא במקום חריגה.", "מיון ימים במקום שמירת סדר הופעה."],
        "אפשר לאסוף את ימי החדר הייחודיים ואז לחשב עבור כל יום את סכום הדיווחים במעבר נפרד. בסעיף ב אפשר לשמור את התוצאות של סעיף א לפני בניית רשימות החריגה.",
        [("סעיף א: סינון חדר",20),("סעיף א: צבירה",30),("סעיף ב: שימוש בעזר וחישוב",30),("סעיף ב: מבנה וסדר",20)])
