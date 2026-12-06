<div dir="rtl">

# בקשות יצירה שנשמרות במאגר

הדרך המהירה היא [טופס Actions](https://github.com/dvicabi/python-lessons/actions/workflows/create-python-exams.yml). תיקייה זו מאפשרת לשמור גם את הבקשה כקובץ שאפשר לעקוב אחריו ב־Git.

## בקשה חדשה

1. יוצרים כאן קובץ JSON דרך **Add file → Create new file** ב־GitHub.
2. שם הקובץ זהה לשדה `id`, בתוספת `.json`. המזהה כולל אותיות אנגליות קטנות, ספרות, מקף או קו תחתון.
3. שומרים ל־`main`. ה־workflow מעבד את הבקשות החדשות ושומר את החבילות ב־[materials/generated](../materials/generated/README.md).

```json
{
  "id": "loops-practice-02",
  "profile": "school_loops",
  "provider": "local",
  "count": 4,
  "minutes": 60,
  "variants": 2,
  "difficulty_min": 1,
  "difficulty_max": 5,
  "topics": ["while", "for", "conditions"],
  "seed": "loops-practice-02"
}
```

אפשר לבחור `profile: "all"` עם `topics: []` כדי להשתמש בנושאי ברירת המחדל של כל המסלולים. `count: 0` ו־`minutes: 0` בוחרים את ברירות המחדל בנפרד לכל מסלול.

`provider: "local"` יוצר וריאציות ממשפחות כתובות. `provider: "openai"` מבקש שאלות חדשות משירות מודל מתוך Actions ומחייב Secret בשם `OPENAI_API_KEY`.

## שמירת היסטוריה

המזהה קבוע. בקשה שכבר פורסמה לא נכתבת שוב. לשינוי הגדרות או ליצירת מבחן נוסף יוצרים קובץ עם מזהה חדש. תוכן קודם אינו נדרס.

בקשת `all-levels-first-run` היא הרצת הפתיחה לכל המסלולים. היא מדגימה יצירה אמיתית ב־Actions; 66 השאלות המקוריות שנכתבו בנפרד נמצאות ב־[חבילות המוכנות](../materials/ready/README.md).

</div>
