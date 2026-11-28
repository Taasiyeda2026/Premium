# PREMIUM-ADAPTATION

מיפוי מדויק של רכיבים שיש להתאים בעת הטמעה ב־Premium.  
**אין לבצע החלפה גורפת של המילה SpaceTech ב־Premium.** יש לשמור את רכיבי המקור כרפרנס ולהחליף נקודתית לפי החלטות פדגוגיות/מיתוג של Premium.

בשלב זה **לא התקבלו החלטות** על שאלות Premium, תוכן או עיצוב.

---

## 1. שאלות החקר ומגבלות תווים

| רכיב | מיקום מקור | הערות להתאמה |
|---|---|---|
| טקסט דף החקר (עברית/ערבית) | `research-data.js` → `window.researchSource` | 37 שאלות; להחליף רק לאחר אישור תוכן Premium |
| רינדור שאלות חקר | `research.js`, `research.css` | לוגיקה משותפת; לא לשנות בלי צורך |
| כניסה | `research.html` / `poster.html?view=research` | |
| מגבלות שדות בפוסטר | `poster.html` (`maxlength` / `data-max`) | ראו טבלה למטה |

### מגבלות תווים נוכחיות בפוסטר (רפרנס SpaceTech)

| שדה | מגבלה |
|---|---:|
| `poster-project` | 35 |
| `short-desc` | 105 |
| `problem` | 85 |
| `target` | 80 |
| `question` | 125 |
| `research` (משולב) | 110 |
| `research1` / `research2` | 55 |
| `findings` / `findings1–3` | 165 / 55 |
| `requirements` / `requirements1–3` | 180 / 60 |
| `solution` | 115 |
| `use` / `use1–3` | 180 / 60 |
| `feedback` / `improvement` / `value` | 60 |
| `slogan` | 85 |

---

## 2. שאלות ותכנים בפרזנטציה

| רכיב | מיקום |
|---|---|
| מבנה 6 שקופיות + טקסטים | `presentation.html` |
| תמונות | `presentation/1.png` … `6.png` |
| כותרות נוכחיות | קול, תנועה, ידיים, מבט, ביטחון, התלהבות |

יש להחליף טקסטים/תמונות לפי תוכן Premium בלבד; המבנה הטכני (ניווט, lightbox, שפות) ניתן לשימור.

---

## 3. תוכן הפרומפטים

| רכיב | מיקום |
|---|---|
| אשף הפרומפט המלא | `prompt.html` |
| מפתח localStorage | `spacetech_prompt_life_v2` |
| ייבוא מפוסטר | `spacetech.poster.visualization.<token>` |
| תבניות EN לתיאור מוצר | אובייקט `EN` בתוך `prompt.html` |

---

## 4. כותרות ושמות התוכנית

| מחרוזת / מיקום | דוגמה במקור |
|---|---|
| `<title>` / כותרת גישה | `SpaceTech \| פוסטר חקר` |
| מותג בסרגל העורך | `SpaceTech \| פוסטר חקר` / `מהחלל לכדור הארץ` |
| תרגום ערבית | `poster-language.js`, מילונים ב־`poster.html` |
| כותרת PDF | `` `${project} - SpaceTech` `` |
| דף בית | `index.html` — SPIN-OFF / טכנולוגיות החלל |

---

## 5. מיתוג ולוגואים

| רכיב | מיקום |
|---|---|
| לוגו תעשיידע ברירת מחדל | `images/logo-1.png` (נטען ב־`#logo-img`) |
| לוגואים בבתי ספר | Storage + RPC `spacetech_school_logo` |
| רקע דף הבית | `images/home-bg.png` |

---

## 6. רקעים

| רכיב | מיקום |
|---|---|
| מקורות WebP | `poster-backgrounds/webp/bg1.webp`… |
| גרסאות immutable + thumbs | `poster-backgrounds/versions/`, `thumbs/` |
| קטלוג | `poster-backgrounds/catalog.js` |
| בסיס legacy לפוסטרים ישנים | `poster-backgrounds/legacy-versions.json` |
| בנייה | `scripts/build-poster-backgrounds.py` |

לשנת פעילות חדשה אפשר להחליף את קובצי ה־webp ולבנות מחדש. אין צורך לשמר `legacy-versions` אם אין פוסטרים ישנים לייבא.

---

## 7. מזהי תוכניות ופעילויות

| מזהה | ערך SpaceTech | מיקום |
|---|---|---|
| `gefen_number` | `'57651'` | מיגרציות Supabase (`poster_private` / בדיקות פעילות) |
| `activity_season` | `'school_2027'` | אותו מקום |
| סינון פעילויות | רק פעילויות פתוחות העומדות בתנאי העונה | RPC `spacetech_poster` |

**Premium חייב להגדיר מזהי gefen/עונה משלו** — אין להשאיר את ערכי SpaceTech בפרודקשן Premium.

---

## 8. שמות טבלאות ופונקציות Supabase

| שם נוכחי | תפקיד | המלצת התאמה |
|---|---|---|
| סכמה `poster_private` | טבלאות פנימיות + RLS | אפשר לשמור או לשנות ל־`premium_poster_private` — החלטה ארכיטקטונית |
| `public.spacetech_poster` | RPC ראשי | לשקול `premium_poster` או פרמטר program |
| `public.spacetech_school_logo` | לוגואים | בהתאם |
| `public.get_current_app_user` | משתמש דשבורד | קיים בדשבורד — לא לשכפל |
| Bucket `spacetech-posters` | מדיה | לשנות ל־`premium-posters` או דומה |

ראו פירוט מלא ב־`SUPABASE-DEPENDENCIES.md`.

---

## 9. Storage ונתיבי אחסון

| נתיב | שימוש |
|---|---|
| `spacetech-posters/<poster-uuid>/<sha256>` | תמונות פוסטר |
| `spacetech-posters/schools/<schoolId>/<sha256>` | לוגו בית ספר |
| Edge `POSTER_ALLOWED_ORIGINS` | CORS לדומיין האתר |

---

## 10. מפתחות אחסון מקומי וטיוטות

| מפתח / DB | מיקום |
|---|---|
| IndexedDB `spacetech-poster-drafts` | `poster-drafts.js` |
| Object store `drafts` | |
| מפתח legacy `spacetech-poster-v1` | טיוטות לפני שדרוג |
| מפתחות `poster:<uuid>` | טיוטה לכל פוסטר |
| `spacetech_prompt_life_v2` | localStorage פרומפט |
| `spacetech.poster.visualization.*` | העברת brief לפוסטר→פרומפט |
| `spacetech_prompt_life_v2:before-poster-import` | גיבוי לפני ייבוא |

לשנת חדשה מומלץ לשנות קידומות ל־`premium…` כדי למנוע התנגשות אם אותו דפדפן פתח גם SpaceTech.

---

## 11. הרשאות ומדיניות RLS

- טבלאות `poster_private.*` עם RLS ללא גישה ישירה מהדפדפן.
- גישה רק דרך RPC.
- תפקידים: `instructor`, `activities_manager`, `admin`, והרשאה `permissions.manage_all_posters`.
- תלוי בטבלאות דשבורד: `public.users`, `public.activities`, `public.contacts_instructors`.

---

## 12. גשר ההתחברות לדשבורד

| רכיב | מיקום |
|---|---|
| לקוח פוסטר | `poster-dashboard-login.js` → `BRIDGE = …/dashboard_system/spin-off-bridge.html` |
| הודעת postMessage | `type: 'spin-off:session'` |
| אימות נתיב בדשבורד | מאפשר `/spin-off/poster.html` (וגם אתגרים) |
| רפרנס | `external-references/dashboard_system/` |

להטמעה ב־Premium יש ליצור גשר ייעודי (או להרחיב את הקיים) עם:

1. Origin/path של אתר Premium.
2. שם הודעה ייעודי (לא חובה לשנות, אך מומלץ להימנע מהתנגשות).
3. עדכון `SPIN_OFF_ORIGIN` / allowlist נתיבים בקוד הדשבורד.

---

## 13. נתיבי ניווט וקישורים

| קישור | מקור |
|---|---|
| בית | `index.html` מכל המסכים |
| פוסטר ↔ חקר | `poster.html?view=research` |
| פוסטר → פרומפט | `prompt.html?posterBrief=` |
| בית → פרזנטציה / פוסטר | `index.html` |
| בית → ספינאוף/אתגרים | **מחוץ לחבילה** |

ב־Premium לעדכן נתיבי GitHub Pages / דומיין, וקישורי בית.

---

## 14. מנגנוני מטמון

| רכיב | מצב ב־SpaceTech |
|---|---|
| Service Worker במערכת הפוסטרים | **לא קיים** |
| Cache-bust בסקריפטים | query `?v=…` על CSS/JS/catalog |
| `cache: 'no-store'` בבקשות ענן | `poster-cloud.js` |
| גשר דשבורד | `Cache-Control: no-store` בעמוד הגשר |

ב־Premium: אם יתווסף SW לאתר הכללי — לוודא שאינו שומר JWT או טיוטות רגישות.

---

## עקרון עבודה מומלץ להטמעה

1. להעתיק את עץ החבילה לסביבת Premium.
2. לעדכן מזהי תוכנית/עונה, שמות RPC/bucket, וגשר דשבורד.
3. רק אז להחליף תוכן פדגוגי, מיתוג ורקעים לפי החלטות Premium.
4. לא להעביר נתוני פוסטרים מעונה קודמת.
