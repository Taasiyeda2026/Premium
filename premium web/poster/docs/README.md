# חבילת העברת מערכת הפוסטרים — SpaceTech → Premium

חבילה עצמאית של מערכת הפוסטרים העדכנית ממאגר SpaceTech (`Taasiyeda2026/spin-off`), מוכנה להטמעה באתר Premium לשנת פעילות חדשה.

**אין בחבילה זו שינוי עיצובי, פדגוגי או פונקציונלי.** רכיבי המקור נשמרו כרפרנס. אין הסבת נתונים קיימים.

## מבנה החבילה

```text
SpaceTech-to-Premium-Transfer/
├── docs/                         # תיעוד ההעברה (קובץ זה ושאר מסמכי החבילה)
│   └── source-reference/         # תיעוד מקורי מממאגר SpaceTech
├── external-references/
│   └── dashboard_system/         # עותקי רפרנס של גשר ההתחברות (מחוץ למאגר)
├── poster.html                   # כניסה ראשית: התחברות + עורך + ניהול
├── research.html                 # הפניה ל־poster.html?view=research
├── presentation.html             # ממשק הפרזנטציה
├── prompt.html                   # ממשק הפרומפט להדמיות
├── poster-access.js / .css       # מסכי התחברות, קבוצות, הרשאות, ניהול
├── poster-cloud.js               # לקוח Supabase / RPC / מדיה
├── poster-dashboard-login.js     # פתיחת חלון גשר הדשבורד
├── poster-drafts.js              # IndexedDB לטיוטות מקומיות
├── poster-language.js            # תרגומי ממשק עברית/ערבית
├── research.js / .css / -data.js # ממשק שאלות החקר
├── poster-backgrounds/           # רקעים (webp מקור + versions/thumbs בנויים)
├── presentation/                 # תמונות שקופיות הפרזנטציה
├── images/                       # לוגו תעשיידע + רקע דף הבית
├── fonts/                        # Tajawal (ערבית)
├── index.html + style.css        # דף בית SpaceTech (ניווט; חלק מהקישורים מחוץ לחבילה)
├── supabase/                     # מיגרציות + Edge Function poster-media
├── scripts/                      # בניית קטלוג רקעים
├── tests/                        # בדיקות מערכת הפוסטרים
└── .github/workflows/            # CI/פריסה של רקעים ובדיקות פוסטר
```

## נקודות כניסה

| מסך | קובץ | הערות |
|---|---|---|
| התחברות / ניהול / עורך פוסטר | `poster.html` | כולל קודי מדריך/קבוצה, דשבורד, ארכיון |
| שאלות חקר | `research.html` או `poster.html?view=research` | מוטמע בתוך עורך הפוסטר |
| פרזנטציה | `presentation.html` | 6 שקופיות |
| פרומפט להדמיות | `prompt.html` | נפתח גם מתוך העורך עם `?posterBrief=` |
| דף בית (הקשר ניווט) | `index.html` | קישורים לאתגרים/בינגו/ספינאוף **אינם** בחבילה |

## הפעלה מקומית (תצוגה סטטית)

```sh
cd SpaceTech-to-Premium-Transfer
python3 -m http.server 8000 --bind 127.0.0.1
# ואז: http://127.0.0.1:8000/poster.html
```

הפעלה מלאה בענן דורשת:

1. פרויקט Supabase עם המיגרציות מ־`supabase/migrations/` (או התאמה ל־Premium).
2. פריסת Edge Function `supabase/functions/poster-media` עם משתני סביבה ו־`POSTER_ALLOWED_ORIGINS`.
3. גשר התחברות בדשבורד (ראו `external-references/dashboard_system/` ו־`SUPABASE-DEPENDENCIES.md`).
4. הגדרת `window.posterCloudConfig` או עדכון ברירות המחדל ב־`poster-cloud.js` לפרויקט היעד.

בניית רקעים מחדש (אם משנים את `poster-backgrounds/webp/`):

```sh
pip install pillow
python3 scripts/build-poster-backgrounds.py
```

בחבילה זו כבר כלולים `versions/`, `thumbs/` ו־`catalog.js` שנבנו מ־main בעת יצירת החבילה, כך שהמערכת רצה ללא שלב בנייה נוסף.

## מסמכי חובה בחבילה

- `FILE-MANIFEST.md` — רשימת קבצים, תפקידים ותלויות
- `PREMIUM-ADAPTATION.md` — מיפוי התאמות ל־Premium (ללא החלפה גורפת)
- `SUPABASE-DEPENDENCIES.md` — טבלאות, RPC, RLS, Storage, דשבורד
- `EXCLUDED-FILES.md` — מה הוצא ולמה
- `VALIDATION-REPORT.md` — תוצאות בדיקות תקינות
- `SOURCE-VERSION.md` — מאגר, ענף, קומיט ותאריך יצירה

## מגבלות החבילה

- אין שינוי במאגר SpaceTech ובמאגר Premium.
- אין מיגרציות/פריסה שבוצעו בפועל.
- אין נתוני קבוצות/תלמידים/פוסטרים אמיתיים.
- גשר הדשבורד נשאר תלות חיצונית (עותק רפרנס בלבד).
- Service Worker אינו קיים במערכת הפוסטרים של SpaceTech.
