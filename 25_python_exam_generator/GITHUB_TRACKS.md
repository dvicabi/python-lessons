<div dir="rtl">

# מסלולי קריאת קוד וכתיבת קוד ב־GitHub


**[פתיחת מחולל המבחנים](https://dvicabi.github.io/python-lessons/exam-generator/)**

האתר מיועד ל־GitHub Pages. אין צורך להפעיל שרת או להתקין Python במחשב.

ארבעת המסלולים נפרדים: תיכון קריאת קוד, תיכון כתיבת קוד, אקדמיה קריאת קוד, אקדמיה כתיבת קוד. במבנה האקדמי הקבוע ארבע שאלות בחלוקה 20/15/35/30, ושני סעיפים תלויים בכל אחת משאלות 3–4.

[יצירת מבחן ישירות דרך GitHub Actions](https://github.com/dvicabi/python-lessons/actions/workflows/generate-python-exams.yml) — בוחרים Run workflow על main. אפשר להשתמש במסלול זה גם כאשר Pages טרם הופעל.

[מאגר המבחנים שנוצרו](generated/README.md).

באתר בוחרים מפרט, לוחצים על יצירה, ומאשרים את הבקשה במסך Submit new issue של GitHub כבעל המאגר. GitHub Actions מייצר, בודק ושומר את הקבצים בענף main, ומחזיר קישורים בתגובה לבקשה. אין צורך במפתח GitHub בדפדפן.

הפעלה ראשונית של Pages: [Settings > Pages](https://github.com/dvicabi/python-lessons/settings/pages), לבחור Source: GitHub Actions, ואז [להריץ Publish Python exam site](https://github.com/dvicabi/python-lessons/actions/workflows/publish-python-exam-site.yml). ההגדרה נדרשת רק פעם אחת.

**המאגר ציבורי**. מצב תרגול מפרסם פתרונות ומדריכים; מצב שאלון בלבד אינו שומר קובצי פתרונות. גם בקשות היצירה ציבוריות. אין לפרסם מידע אישי או שאלונים חסויים.

מנוע המשפחות רץ כולו ב־GitHub; לכתיבה באמצעות מודל נדרש Secret בשם OPENAI_API_KEY (ולפי הצורך Repository Variable בשם OPENAI_MODEL). לא ניתן להבטיח יצירת רעיונות בלתי מוגבלת באמצעות קטלוג סופי, והפתרונות של מודל אינם מורצים אוטומטית.


[11 חבילות הלימוד המוכנות](materials/ready/README.md) · [יצירה לכל רמות הלימוד](README.md)

</div>
