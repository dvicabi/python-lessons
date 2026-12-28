<div dir="rtl">

# מדריך תרגול · נוסח א · הזמנת חדרי חזרות

[לתרגול ובדיקה באתר](https://python-exam-center.vercel.app/#intro-01) · [כל המבחנים](README.md) · [למבחן](exam-01.md) · [לפתרון המלא](solution-01.md) · [מדריך להדפסה](guide-01.pdf)

נסו לפתור לבד. נתקעתם? פתחו רמז אחד, נסו שוב ורק אז עברו לרמז הבא. אחרי שכתבתם תשובה, בדקו את הטעויות הנפוצות והשוו לדרך החלופית.

<a name="contents"></a>

## לאיזו שאלה הגעתם?

[שאלה 1](#q1) · [שאלה 2](#q2) · [שאלה 3](#q3) · [שאלה 4](#q4) · [שאלה 5](#q5) · [שאלה 6](#q6) · [שאלה 7](#q7)

**שאלה 7** · [סעיף א](#q7a) · [סעיף ב](#q7b) · [סעיף ג](#q7c) · [סעיף ד](#q7d) · [סעיף ה](#q7e)

[תרגיל נוסף לבדיקה עצמית](#practice) · [מבחן להדפסה](exam-01.pdf) · [פתרון ומחוון להדפסה](solution-01.pdf)

## חלק א · קריאת קוד והסבר

בחרו שתיים משלוש השאלות. כתבו את הפלט לפי סדר השורות והסבירו את הכלל שהקוד מיישם.

<a name="q1"></a>

### שאלה 1 · מתי מוסיפים נקודה? · 15 נקודות

<details>
<summary>רמז 1 · הבנת השאלה</summary>

כתבו את המילה <code dir="ltr">tomato</code> עם אינדקס מעל כל אות. באיזה מספר מתחילה הספירה?

</details>

<details>
<summary>רמז 2 · בחירת דרך פעולה</summary>

סמנו את המקומות הזוגיים בקו ואת האות <code dir="ltr">o</code> בעיגול. מה דורשת המילה <code dir="ltr">or</code>?

</details>

<details>
<summary>רמז 3 · צעד לקראת הפתרון</summary>

השוו בין <code dir="ltr">i = 1</code> לבין <code dir="ltr">i = 3</code>. שניהם אי־זוגיים, אבל רק באחד מהם האות היא <code dir="ltr">o</code>. מה יתווסף בכל מקרה?

</details>

<details>
<summary>טעויות נפוצות ואיך להימנע מהן</summary>

* אם מתחילים לספור מ־1, האות הראשונה מקבלת בטעות נקודה. התחילו מ־0.
* גם כששתי הבדיקות נכונות מוסיפים תו אחד בלבד. בדקו שאורך התוצאה שווה לאורך המילה.

</details>

<details>
<summary>דרך פתרון חלופית</summary>

אפשר לחפש רק את המקומות שיקבלו נקודה. סמנו כל אינדקס אי־זוגי שהאות בו שונה מ־<code dir="ltr">o</code>, ואז כתבו את שאר האותיות בגדול.

</details>

[חזרה לשאלה במבחן](exam-01.md#q1) · [לפתרון השאלה](solution-01.md#q1) · [לתוכן המדריך](#contents)

---

<a name="q2"></a>

### שאלה 2 · מי קובע את הסימן? · 15 נקודות

<details>
<summary>רמז 1 · הבנת השאלה</summary>

ליד כל מספר כתבו גם את האינדקס שלו. איזו בדיקה מתייחסת למקום ואיזו למספר עצמו?

</details>

<details>
<summary>רמז 2 · בחירת דרך פעולה</summary>

בחרו קודם סימן אחד לכל מספר. בדקו את <code dir="ltr">elif</code> רק אם התנאי הראשון נכשל.

</details>

<details>
<summary>רמז 3 · צעד לקראת הפתרון</summary>

בדקו את הזוגות <code dir="ltr">(1, 8)</code> ו־<code dir="ltr">(4, 6)</code>. שני הערכים זוגיים. באיזה מהם כבר נבחר הענף הראשון?

</details>

<details>
<summary>טעויות נפוצות ואיך להימנע מהן</summary>

* הערך 8 לא עובר גם חיבור וגם חיסור. ברגע שנבחר ענף מדלגים על השאר.
* ערך של 5 עומד בדרישה <code dir="ltr">value &gt;= 5</code>. עדיין צריך לבדוק את האינדקס שלו.

</details>

<details>
<summary>דרך פתרון חלופית</summary>

כתבו מתחת לכל מספר את הסימן שלו. חברו בנפרד את כל הערכים שסומנו <code dir="ltr">H</code> והפחיתו את סכום הערכים שסומנו <code dir="ltr">E</code>. השאירו את כל הסימנים בסדר המקורי.

</details>

[חזרה לשאלה במבחן](exam-01.md#q2) · [לפתרון השאלה](solution-01.md#q2) · [לתוכן המדריך](#contents)

---

<a name="q3"></a>

### שאלה 3 · מי עובר את הסף? · 15 נקודות

<details>
<summary>רמז 1 · הבנת השאלה</summary>

מה משתנה ברשימה <code dir="ltr">result</code> בכל פעם שמתבצעת הקריאה <code dir="ltr">append</code>?

</details>

<details>
<summary>רמז 2 · בחירת דרך פעולה</summary>

הציבו <code dir="ltr">limit = 5</code>. לכל מספר שאלו אם הוא מגיע לסף ואם כבר הוכנס לתוצאה.

</details>

<details>
<summary>רמז 3 · צעד לקראת הפתרון</summary>

עקבו אחרי הפעם השנייה ש־8 מופיע. אחר כך בדקו את 5 בדיוק על הסף. ספרו את האיברים רק בסוף.

</details>

<details>
<summary>טעויות נפוצות ואיך להימנע מהן</summary>

* בדיקה מול <code dir="ltr">numbers</code> תמצא תמיד את המספר הנוכחי. את הכפילות בודקים מול <code dir="ltr">result</code>.
* מיון משנה את סדר ההופעה. גם כשכל הערכים נכונים, סדר שגוי משנה את הפלט.

</details>

<details>
<summary>דרך פתרון חלופית</summary>

מחקו על הנייר את כל ההופעות החוזרות והשאירו את הראשונה. עכשיו מחקו ערכים קטנים מ־5. זה עובד כי כל העתק של מספר עובר אותה בדיקת סף.

</details>

[חזרה לשאלה במבחן](exam-01.md#q3) · [לפתרון השאלה](solution-01.md#q3) · [לתוכן המדריך](#contents)

## חלק ב · שאלות רב־ברירה

בחרו שתיים משלוש השאלות. נסו לחזות את התוצאה לפני שאתם משווים בין האפשרויות.

<a name="q4"></a>

### שאלה 4 · מה נשמר במשתנה count? · 10 נקודות

<details>
<summary>רמז 1 · הבנת השאלה</summary>

האם <code dir="ltr">13</code> ו־<code dir="ltr">&quot;13&quot;</code> ממלאים שניהם את הדרישה? רשמו ליד כל אחד את הטיפוס שלו.

</details>

<details>
<summary>רמז 2 · בחירת דרך פעולה</summary>

החליפו את הקריאה ל־<code dir="ltr">input</code> במחרוזת <code dir="ltr">&quot;12&quot;</code>. התקדמו מהסוגריים הפנימיים החוצה.

</details>

<details>
<summary>רמז 3 · צעד לקראת הפתרון</summary>

בדקו מה נמצא משני צדי <code dir="ltr">+</code> בזמן הביצוע. אחרי החיבור חפשו המרה נוספת שעשויה לשנות את הטיפוס.

</details>

<details>
<summary>טעויות נפוצות ואיך להימנע מהן</summary>

* חיבור שתי מחרוזות מצמיד אותן. המרה למספר אחרי ההצמדה כבר לא תהפוך אותה לחיבור חשבוני.
* הדפסה רגילה של מספר ושל מחרוזת יכולה להיראות זהה. בדקו את הערך וגם את הטיפוס.

</details>

<details>
<summary>דרך פתרון חלופית</summary>

נסו קלט קטן כמו <code dir="ltr">&quot;2&quot;</code>. ליד כל אפשרות כתבו את מה שיציג <code dir="ltr">repr(count)</code>. כך קל להבחין בין <code dir="ltr">3</code>, <code dir="ltr">&quot;3&quot;</code> ו־<code dir="ltr">21</code> לפני שחוזרים לקלט המקורי.

</details>

[חזרה לשאלה במבחן](exam-01.md#q4) · [לפתרון השאלה](solution-01.md#q4) · [לתוכן המדריך](#contents)

---

<a name="q5"></a>

### שאלה 5 · שני רווחים בין מילים · 10 נקודות

<details>
<summary>רמז 1 · הבנת השאלה</summary>

סמנו את רצפי האותיות במחרוזת. כמה מהם יש בין תחילת השורה לסופה?

</details>

<details>
<summary>רמז 2 · בחירת דרך פעולה</summary>

בדקו אם ל־<code dir="ltr">split()</code> הועבר מפריד. בלי מפריד, רצף של רווחים מפריד פעם אחת.

</details>

<details>
<summary>רמז 3 · צעד לקראת הפתרון</summary>

כתבו כל מילה בתא, מספרו את התאים מ־0 ובדקו בנפרד מה מחזירים <code dir="ltr">words[1]</code> ו־<code dir="ltr">len(words)</code>.

</details>

<details>
<summary>טעויות נפוצות ואיך להימנע מהן</summary>

* שימוש ב־<code dir="ltr">split(&quot; &quot;)</code> היה יוצר איבר ריק בין שני הרווחים. בקריאה הנתונה אין מפריד מפורש.
* בהדפסת הרשימה יש סוגריים ומירכאות. בהדפסת מילה יחידה המירכאות אינן חלק מהפלט.

</details>

<details>
<summary>דרך פתרון חלופית</summary>

התחילו מהתשובות. בכל אפשרות השוו את השורה השנייה לאיבר שבאינדקס 1 בשורה הראשונה, ואת השורה השלישית למספר האיברים המוצגים.

</details>

[חזרה לשאלה במבחן](exam-01.md#q5) · [לפתרון השאלה](solution-01.md#q5) · [לתוכן המדריך](#contents)

---

<a name="q6"></a>

### שאלה 6 · הכפלה עד הגבול · 10 נקודות

<details>
<summary>רמז 1 · הבנת השאלה</summary>

איזו שורה מתבצעת ראשונה אחרי בדיקה מוצלחת של התנאי?

</details>

<details>
<summary>רמז 2 · בחירת דרך פעולה</summary>

רשמו שתי עמודות, אחת לערך בזמן ההדפסה ואחת לערך אחרי ההכפלה. כל שורה חדשה מתחילה בבדיקה.

</details>

<details>
<summary>רמז 3 · צעד לקראת הפתרון</summary>

עצרו כשהגעתם ל־24. האם <code dir="ltr">24 &lt;= 24</code> נכון? אחרי הכפלה נוספת, איפה תתבצע הבדיקה הבאה?

</details>

<details>
<summary>טעויות נפוצות ואיך להימנע מהן</summary>

* אם מתחילים את הפלט ב־6, הקדמתם את ההכפלה להדפסה.
* הערך האחרון שנשמר במשתנה יכול להישאר מחוץ לפלט. הוא צריך לעבור עוד בדיקה כדי להופיע בשורה חדשה.

</details>

<details>
<summary>דרך פתרון חלופית</summary>

בדקו כל אפשרות מהסוף. המספר האחרון שמודפס צריך לעמוד בתנאי, והכפלתו צריכה להפר אותו. אחר כך בדקו שהרצף מתחיל ב־3 ומוכפל בכל צעד.

</details>

[חזרה לשאלה במבחן](exam-01.md#q6) · [לפתרון השאלה](solution-01.md#q6) · [לתוכן המדריך](#contents)

---

<a name="q7"></a>

## שאלה 7 · הזמנת חדרי חזרות · 50 נקודות

[חזרה לשאלה במבחן](exam-01.md#q7) · [לפתרון השאלה](solution-01.md#q7) · [לתוכן המדריך](#contents)

פתרו את כל חמשת הסעיפים. מבנה הפעולה הוא <code dir="ltr">[action, band, hours]</code>.

[סעיף א](#q7a) · [סעיף ב](#q7b) · [סעיף ג](#q7c) · [סעיף ד](#q7d) · [סעיף ה](#q7e)

<a name="q7a"></a>

### סעיף א · בדיקת הזמנה או ביטול · 10 נקודות

<code dir="ltr">valid_booking(entry)</code>

<details>
<summary>רמז 1 · הבנת השאלה</summary>

האם אפשר לקבוע שבקשת ביטול כתובה נכון גם בלי לדעת כמה שעות הוזמנו?

</details>

<details>
<summary>רמז 2 · בחירת דרך פעולה</summary>

בדקו את אורך <code dir="ltr">entry</code> לפני קריאת השדות. איזה שדה מציין את הפעולה ואיזה מציין שעות?

</details>

<details>
<summary>רמז 3 · צעד לקראת הפתרון</summary>

אחרי בדיקת האורך, בדקו ש־<code dir="ltr">entry[0]</code> הוא <code dir="ltr">&quot;book&quot;</code> או <code dir="ltr">&quot;cancel&quot;</code> וש־<code dir="ltr">entry[2]</code> חיובי בשני המקרים.

</details>

<details>
<summary>טעויות נפוצות ואיך להימנע מהן</summary>

* גישה לשדה השלישי ברשימה קצרה תגרום לשגיאה. גם רשימה עם שדה רביעי צריכה להידחות.
* הביטוי <code dir="ltr">action == &quot;book&quot; or &quot;cancel&quot;</code> מתקבל גם לפעולה לא מוכרת. השוו במפורש בשני הצדדים.

</details>

<details>
<summary>דרך פתרון חלופית</summary>

אפשר לכתוב תנאי אחד עם <code dir="ltr">and</code>. התחילו ב־<code dir="ltr">len(entry) == 3</code>, המשיכו בבדיקת שייכות לרשימת הפעולות וסיימו במספר השעות. אם האורך שגוי, פייתון תעצור את הבדיקה מיד.

</details>

[חזרה לסעיף במבחן](exam-01.md#q7a) · [לפתרון הסעיף](solution-01.md#q7a) · [לתוכן המדריך](#contents)

---

<a name="q7b"></a>

### סעיף ב · מה קורה בביטול מלא? · 15 נקודות

<code dir="ltr">update_hours(bookings, entry)</code>

<details>
<summary>רמז 1 · הבנת השאלה</summary>

להקה הזמינה 4 שעות. מה ההבדל בין ביטול של 4 שעות לביטול של 5?

</details>

<details>
<summary>רמז 2 · בחירת דרך פעולה</summary>

בהזמנה חדשה צריך ערך התחלתי. בביטול בדקו קודם שיש להקה ושיש מספיק שעות.

</details>

<details>
<summary>רמז 3 · צעד לקראת הפתרון</summary>

התחילו מ־8 שעות ונסו לבטל 9 ואז 8. כתבו לכל פעולה בנפרד מה מוחזר ומה נשאר במילון.

</details>

<details>
<summary>טעויות נפוצות ואיך להימנע מהן</summary>

* איפוס אחרי ביטול גדול מדי משנה הזמנה שנדרשה להישאר כפי שהייתה. בדקו לפני החיסור.
* מחיקת המפתח בביטול מלא מעלימה את הלהקה. שמרו אותה עם אפס שעות.

</details>

<details>
<summary>דרך פתרון חלופית</summary>

אפשר לחשב יתרה מוצעת. קראו את היתרה עם <code dir="ltr">bookings.get(band, 0)</code>, הוסיפו או החסירו וסרבו לתוצאה שלילית לפני הכתיבה. גם ביטול של להקה חסרה יידחה כי הכמות חיובית.

</details>

[חזרה לסעיף במבחן](exam-01.md#q7b) · [לפתרון הסעיף](solution-01.md#q7b) · [לתוכן המדריך](#contents)

---

<a name="q7c"></a>

### סעיף ג · הזמנות לפי הסדר · 10 נקודות

<code dir="ltr">process_bookings(entries)</code>

<details>
<summary>רמז 1 · הבנת השאלה</summary>

איזו פעולה בדוגמה כתובה בצורה לא תקינה ואיזו כתובה נכון אבל אי אפשר לבצע אותה?

</details>

<details>
<summary>רמז 2 · בחירת דרך פעולה</summary>

פתחו מילון אחד לפני הלולאה. העבירו כל שורה ל־<code dir="ltr">valid_booking</code> ורק שורה תקינה ל־<code dir="ltr">update_hours</code>.

</details>

<details>
<summary>רמז 3 · צעד לקראת הפתרון</summary>

השוו את השורות של <code dir="ltr">hold</code> ושל הביטול עבור <code dir="ltr">Wave</code>. אחרי שתיהן צריך להגיע לביטול של <code dir="ltr">Echo</code>. איפה תמקמו את <code dir="ltr">return</code>?

</details>

<details>
<summary>טעויות נפוצות ואיך להימנע מהן</summary>

* השמה של תוצאת <code dir="ltr">update_hours</code> אל <code dir="ltr">bookings</code> תחליף את המילון בערך בוליאני.
* יצירת מילון חדש בכל סבב מוחקת את ההיסטוריה. בדקו ששתי הזמנות רצופות לאותה להקה מצטברות.

</details>

<details>
<summary>דרך פתרון חלופית</summary>

אפשר לסרוק את <code dir="ltr">entries</code> בעזרת <code dir="ltr">while</code> ואינדקס. קראו את ההזמנה הנוכחית וקדמו את האינדקס לפני בדיקתה, כך שגם הזמנה פסולה לא תעכב את הסריקה.

</details>

[חזרה לסעיף במבחן](exam-01.md#q7c) · [לפתרון הסעיף](solution-01.md#q7c) · [לתוכן המדריך](#contents)

---

<a name="q7d"></a>

### סעיף ד · מי נחשבת להקה קבועה? · 10 נקודות

<code dir="ltr">regular_bands(bookings, minimum)</code>

<details>
<summary>רמז 1 · הבנת השאלה</summary>

בסף של 4 שעות, מה צריך לקרות ללהקה עם 3 שעות, עם 4 ועם 5?

</details>

<details>
<summary>רמז 2 · בחירת דרך פעולה</summary>

כתבו לכל להקה זוג של שם ושעות. איזה חלק משווים ואיזה חלק מוסיפים לרשימה?

</details>

<details>
<summary>רמז 3 · צעד לקראת הפתרון</summary>

נסו את <code dir="ltr">Luna</code> עם 4 שעות. המילה ״לפחות״ כוללת שוויון. צרפו את השם כאשר <code dir="ltr">hours &gt;= minimum</code>.

</details>

<details>
<summary>טעויות נפוצות ואיך להימנע מהן</summary>

* תנאי עם <code dir="ltr">&gt;</code> בלבד ישמיט להקה שנמצאת בדיוק על הסף.
* הוספת מספר השעות מחזירה רשימת מספרים. בדקו שכל איבר ברשימה הוא שם של להקה.

</details>

<details>
<summary>דרך פתרון חלופית</summary>

אפשר לעבור על <code dir="ltr">bookings.items()</code> ולקבל בכל סבב את <code dir="ltr">band</code> ואת <code dir="ltr">hours</code> יחד. כך אפשר להשוות את השעות ולהוסיף את השם בלי לחפש אותו שוב במילון.

</details>

[חזרה לסעיף במבחן](exam-01.md#q7d) · [לפתרון הסעיף](solution-01.md#q7d) · [לתוכן המדריך](#contents)

---

<a name="q7e"></a>

### סעיף ה · מה מעבירים לסינון? · 5 נקודות

<details>
<summary>רמז 1 · הבנת השאלה</summary>

מה מתוך שתי שורות הפלט מתאר את כל הלהקות ומה מתאר רק את הלהקות הקבועות?

</details>

<details>
<summary>רמז 2 · בחירת דרך פעולה</summary>

הפעילו את <code dir="ltr">process_bookings</code> פעם אחת על <code dir="ltr">entries</code> ושמרו את המילון. איזה סף נקבע כאן?

</details>

<details>
<summary>רמז 3 · צעד לקראת הפתרון</summary>

עקבו אחרי <code dir="ltr">Wave</code>. לפני הסינון יש גם ניסיון ביטול וגם הזמנה נוספת. הדפיסו את המילון הסופי ואז הפעילו עליו <code dir="ltr">regular_bands</code> עם 4.

</details>

<details>
<summary>טעויות נפוצות ואיך להימנע מהן</summary>

* תוצאת <code dir="ltr">print</code> היא <code dir="ltr">None</code>. שמרו את מה שפונקציית העיבוד החזירה ורק אז הדפיסו.
* סינון לפני ההזמנה האחרונה עלול לפספס להקה שהגיעה לסף. עבדו את כל הרשימה קודם.

</details>

<details>
<summary>דרך פתרון חלופית</summary>

אפשר לשמור מראש גם את רשימת הלהקות במשתנה <code dir="ltr">bands</code>. מאחר שהסינון שומר על המילון, אפשר לחשב את שני הערכים ורק אז להדפיס כל אחד בשורה נפרדת לפי הסדר.

</details>

[חזרה לסעיף במבחן](exam-01.md#q7e) · [לפתרון הסעיף](solution-01.md#q7e) · [לתוכן המדריך](#contents)

---

<a name="practice"></a>

## תרגיל נוסף · שלוש להקות וביטול מלא

כתבו על דף מה יוחזר בכל שלב ומה יישאר במילון. חזו את שתי שורות הפלט. כדי לבדוק את עצמכם, הריצו את הקטע אחרי ארבע הפונקציות שכתבתם בסעיפים א עד ד.

<div dir="ltr">

```python
entries = [
    ["book", "Jet", 4],
    ["cancel", "Jet", 6],
    ["hold", "Jet", 2],
    ["book", "Iris", 4],
    ["cancel", "Jet", 4],
    ["book", "Nova", 6]
]
bookings = process_bookings(entries)
print(bookings)
print(regular_bands(bookings, 4))
```

</div>

איך משפיעים שני הביטולים של <code dir="ltr">Jet</code> על היתרה? מה ההבדל בין הכישלון בשורה 2 לכישלון בשורה 3?

<details>
<summary>בדיקה עצמית · טבלת מעקב, פלט והסבר</summary>

בעמודה <code dir="ltr">Valid</code> רואים אם הפעולה תקינה. <code dir="ltr">Applied</code> מציינת אם היא בוצעה. <code dir="ltr">Skipped</code> מציין שפונקציית העדכון לא הופעלה.

<div dir="ltr">

| # | Valid | Applied | State |
| --- | --- | --- | --- |
| `1` | `True` | `True` | `{"Jet": 4}` |
| `2` | `True` | `False` | `{"Jet": 4}` |
| `3` | `False` | `Skipped` | `{"Jet": 4}` |
| `4` | `True` | `True` | `{"Jet": 4, "Iris": 4}` |
| `5` | `True` | `True` | `{"Jet": 0, "Iris": 4}` |
| `6` | `True` | `True` | `{"Jet": 0, "Iris": 4, "Nova": 6}` |

</div>

לביטול הראשון חסרות שעתיים. הפעולה <code dir="ltr">hold</code> נפסלת כבר בבדיקת המבנה. הביטול של 4 שעות מצליח ומשאיר את <code dir="ltr">Jet</code> במילון. <code dir="ltr">Iris</code> מגיעה בדיוק לסף.

**פלט אפשרי**

<div dir="ltr">

```text
{'Jet': 0, 'Iris': 4, 'Nova': 6}
['Iris', 'Nova']
```

</div>

סדר השמות ברשימה אינו משנה. הוסיפו את שתי הבדיקות בסוף הקטע. כשהן עוברות אין פלט נוסף.

<div dir="ltr">

```python
assert bookings == {"Jet": 0, "Iris": 4, "Nova": 6}
assert sorted(regular_bands(bookings, 4)) == ["Iris", "Nova"]
```

</div>

</details>

[לשאלה 7 במבחן](exam-01.md#q7) · [לבדיקות נוספות בפתרון](solution-01.md#checks) · [לתוכן המדריך](#contents)

---

[כל המבחנים](README.md) · [למבחן](exam-01.md) · [לפתרון המלא](solution-01.md) · [מדריך להדפסה](guide-01.pdf)

**מדריכים לנוסחים נוספים** · [נוסח ב](guide-02.md) · [נוסח ג](guide-03.md) · [נוסח ד](guide-04.md)

</div>
