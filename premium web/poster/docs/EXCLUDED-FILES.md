# EXCLUDED-FILES

רכיבים שהוצאו מהחבילה לאחר בדיקה שאינם נדרשים להפעלת סביבת הפוסטרים / הפרזנטציה / הפרומפט בשנת פעילות חדשה.

## אתר SpaceTech שאינו סביבת פוסטרים

| נתיב | סיבה |
|---|---|
| `bingo/**` | משחק בינגו; אינו חלק ממערכת הפוסטרים |
| `challenge/**` | אתגרי הקורס (כולל `group-auth.js` לאתגרים) |
| `challenge/ar/**` | גרסאות ערבית של האתגרים |
| `leak/`, `navigation/`, `observe/`, `plants/` | תמונות אתגרים בשורש המאגר |
| `images/challenges/**` | נכסי תמונה לאתגרים בלבד |
| `spinoff.html`, `spinoff-work.html` | פעילות ספינאוף/בינגו; לא עורך פוסטר |
| `404.html` | הפניות ישנות לנתיבי אתגרים בלבד |

## כפילויות וגרסאות שהוחלפו

| נתיב | סיבה |
|---|---|
| `prompt-v2.html` | זהה בייט־לבייט ל־`prompt.html`; הכניסה הפעילה היא `prompt.html` |
| `poster-backgrounds/bg1.png` … `bg14.png` | מקורות PNG גדולים (~37MB) שאינם בשימוש בזמן ריצה; WebP ב־`webp/` הוא המקור הסמכותי לבנייה |
| `poster-backgrounds/thumbs/bgN.webp` (שמות ישנים) | הוחלפו ב־thumbs עם hash שנבנו ל־catalog הפעיל |

## תשתית שאינה נדרשת להעברה

| נתיב | סיבה |
|---|---|
| `.git/**` | מאגר המקור נשאר ללא שינוי; החבילה עצמאית |
| `README.md` (שורש המאגר) | מתאר אתר SpaceTech הכללי; הוחלף ב־`docs/README.md` של החבילה |
| גופני `fonts/` שאינם Tajawal | אינם מקושרים ממסכי הפוסטר/פרזנטציה/פרומפט (Heebo נטען מ־Google Fonts) |

## נתונים, סודות ותוצרים

| סוג | סיבה |
|---|---|
| נתוני קבוצות/תלמידים/פוסטרים אמיתיים | שנת פעילות חדשה — אין הסבת נתונים; לא נכללו dumps |
| סיסמאות / refresh tokens / service role keys | לא קיימים במאגר הסטטי; Edge Function קורא מ־env בלבד |
| תוצרי `test-results/`, `_site/`, קבצי cache | תוצרי פיתוח/CI מקומיים |

## קישורים שנשארו בכוונה אך מצביעים מחוץ לחבילה

- `index.html` מקשר ל־`spinoff.html`, `challenge/…`, וכו' — הקבצים הוצאו; הקישורים מתועדים ב־`VALIDATION-REPORT.md`.
- `poster-dashboard-login.js` פותח `https://taasiyeda2026.github.io/dashboard_system/spin-off-bridge.html` — תלות חיצונית מתועדת; עותק רפרנס ב־`external-references/`.

## מה נבדק לפני הוצאה

כל רכיב שהוצא נבדק מול נקודות הכניסה `poster.html`, `presentation.html`, `prompt.html`, `research.html` ומול ייבואים מודולריים (`poster-access.js` → cloud/drafts/language/dashboard-login). לא הוסר קובץ שנדרש לשרשרת טעינה של אחד הממשקים הללו.
