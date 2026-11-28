# SUPABASE-DEPENDENCIES

מיפוי תלויות הענן של מערכת הפוסטרים.  
הבחנה: **קיים במאגר SpaceTech / בפרויקט המשותף** לעומת **דורש הקמה או התאמה ב־Premium**.

פרויקט המקור (SpaceTech): `szinlhjuwyiyszdpsdop` (`https://szinlhjuwyiyszdpsdop.supabase.co`).

---

## 1. קבצי תשתית בחבילה (קיימים)

| קובץ | תפקיד |
|---|---|
| `supabase/migrations/20261125130000_cloud_posters.sql` | סכמה, טבלאות, RPC בסיסי, bucket, grants |
| `…/20261125142634_poster_allow_empty_participants_on_creation.sql` | יצירה ללא משתתפים |
| `…/20261125172304_spacetech_submission_school_logos.sql` | לוגואים + שליחה |
| `…/20261125172643_restrict_school_logo_rpc_to_staff.sql` | הגבלת RPC לוגו לצוות |
| `…/20261125174151_editable_poster_school_class.sql` | עריכת בית ספר/כיתה |
| `…/20261128104853_poster_manage_all_permission.sql` | הרשאת `manage_all_posters` |
| `supabase/functions/poster-media/index.ts` | Edge Function להעלאה/הורדה |
| `poster-cloud.js` | לקוח דפדפן |
| `docs/source-reference/cloud-posters.md` | תיעוד ארכיטקטורה |
| `docs/source-reference/supabase-production-readonly.sql` | שאילתת אימות read-only (מטה־דאטה/ספירות) |

---

## 2. סכמות וטבלאות

### קיים במיגרציות הפוסטרים (להקים/להתאים ב־Premium)

| אובייקט | סוג | RLS |
|---|---|---|
| `poster_private` | schema | — |
| `poster_private.instructor_codes` | table | enabled, אין מדיניות דפדפן |
| `poster_private.tickets` | table | enabled |
| `poster_private.issued_codes` | table | enabled |
| `poster_private.posters` | table | enabled |
| `poster_private.sessions` | table | enabled |
| `poster_private.attempts` | table | enabled (rate limit) |

### קיים במערכת הדשבורד (תלות חיצונית — לא מוגדר בחבילה)

| אובייקט | שימוש בפוסטרים |
|---|---|
| `public.users` | אימות צוות, תפקידים, `permissions` |
| `public.activities` | שיוך פעילות, בית ספר, כיתה, `gefen_number`, `activity_season`, מנהל |
| `public.contacts_instructors` | היקף מנהל פעילויות (`direct_manager`) |
| `auth.users` / GoTrue | התחברות צוות |
| `public.get_current_app_user` | RPC קיים בדשבורד |
| מדיניות SELECT על activities/users | **לא** מעניקות גישת פוסטר; ה־RPC בודק עצמאית |

### Storage

| אובייקט | סטטוס |
|---|---|
| Bucket `spacetech-posters` (פרטי, עד 8MB, סוגי תמונה) | נוצר במיגרציה |
| מדיניות שמונעת גישת דפדפן ישירה לאובייקטי הפוסטר | במיגרציה |
| שימוש ב־service role מתוך Edge בלבד | דורש מפתח שרת ב־runtime |

---

## 3. פונקציות RPC

| פונקציה | קורא | סטטוס |
|---|---|---|
| `public.spacetech_poster(p_action, p)` | דפדפן (anon/authenticated) + Edge | קיים במיגרציות |
| `public.spacetech_school_logo(p_action, p)` | צוות מורשה | קיים במיגרציות |
| `public.get_current_app_user()` | דשבורד + `verifyPosterStaff` | **קיים בדשבורד** — לא בחבילה |
| פונקציות עזר ב־`poster_private.*` | פנימי ל־RPC | קיים במיגרציות |

### פעולות `spacetech_poster` (מהקוד והמיגרציות)

| `p_action` | תפקיד |
|---|---|
| `activities` | לאחר קוד מדריך — רשימת פעילויות מורשות |
| `create` | יצירת פוסטר (idempotent עם request UUID) |
| `resume` | כניסת קבוצה עם קוד פוסטר |
| `load` | טעינת פוסטר |
| `save` | שמירה עם בדיקת revision |
| `submit` | שליחה |
| `manage` | מסך ניהול מדריך/מנהל |
| `rotate` / `delete` / `archive` / `unarchive` / `restore` | ניהול מחזור חיים |
| `media` | אישור קריאה/כתיבה למדיה (נקרא מ־Edge) |
| `logo_media` | אישור מדיה ללוגו בהקשר פוסטר |

### פעולות `spacetech_school_logo`

| `p_action` | תפקיד |
|---|---|
| `list` | רשימת בתי ספר + מצב לוגו |
| `set` / `remove` | עדכון לוגו |
| (media דרך Edge) | העלאה/הורדה |

---

## 4. תנאי תוכנית קשיחים (חייבים התאמה ל־Premium)

```sql
gefen_number = '57651'
activity_season = 'school_2027'
```

מופיעים במיגרציות ובתיעוד. לשנת Premium חדשה יש להגדיר ערכים חדשים במכוון — **אין להעתיק את מזהי SpaceTech לפרודקשן Premium**.

---

## 5. Edge Function `poster-media`

| פריט | ערך / דרישה |
|---|---|
| קובץ | `supabase/functions/poster-media/index.ts` |
| סביבה | `SUPABASE_URL`, `SUPABASE_ANON_KEY`, `SUPABASE_SERVICE_ROLE_KEY`, `POSTER_ALLOWED_ORIGINS` |
| ברירת origins | `https://taasiyeda2026.github.io` |
| JWT gateway | לפי תיעוד המקור — מנוטרל; האכיפה ב־RPC |
| סטטוס ל־Premium | **דורש פריסה מחדש** עם origin של Premium |

מפתח ה־service role **אינו** בחבילה ואין לכלול אותו בגיט.

---

## 6. לקוח הדפדפן

| פריט | מיקום | הערות |
|---|---|---|
| URL פרויקט | `poster-cloud.js` | ברירת מחדל לפרויקט SpaceTech; ניתן לדרוס ב־`window.posterCloudConfig.url` |
| Publishable key | `poster-cloud.js` | מפתח publishable ציבורי של המקור; ל־Premium להגדיר מפתח משלו ב־`posterCloudConfig.publishableKey` |
| Auth user | `/auth/v1/user` | |
| Sessions תלמידים | כותרת `x-poster-session` | |

המפתח ה־publishable שבמקור הוא מפתח ציבורי לקליינט (לא service role). אין בחבילה סיסמאות או refresh tokens.

---

## 7. תלויות דשבורד (חיצוניות)

| רכיב | מיקום | סטטוס |
|---|---|---|
| עמוד גשר | `dashboard_system/spin-off-bridge.html` | **חיצוני** — רפרנס ב־`external-references/` |
| לוגיקת גשר | `frontend/src/spin-off-bridge-page.js` | חיצוני |
| Allowlist / state | `frontend/src/spin-off-session-bridge.js` | חיצוני; מאפשר `/spin-off/poster.html` |
| התחברות מלאה (username/password/MFA) | אפליקציית הדשבורד | חיצוני; הפוסטר מקבל רק access token קצר־חיים |
| טבלאות users/activities/contacts | DB משותף | קיים; Premium צריך פעילויות עם מזהי תוכנית מתאימים |

---

## 8. מה קיים לעומת מה דורש הקמה ב־Premium

| רכיב | קיים ב־SpaceTech | ל־Premium |
|---|---|---|
| מיגרציות פוסטר + RPC | כן (בחבילה) | להחיל/להתאים שמות ומזהי תוכנית — **לא הוחל כאן** |
| Bucket + מדיניות | כן | ליצור bucket ייעודי / לא לערבב עונות |
| Edge Function | כן (קוד בחבילה) | לפרוס מחדש עם origins ומפתחות Premium |
| `get_current_app_user` + Auth | בדשבורד | לוודא זמין באותו פרויקט או לחבר פרויקט משותף |
| גשר login | בדשבורד | להתאים path/origin ל־Premium |
| נתוני קבוצות/פוסטרים | בפרודקשן SpaceTech | **לא להעביר** — שנה חדשה |
| RLS על `poster_private` | כן | לשמור דפוס: אין גישת דפדפן ישירה |

---

## 9. בדיקות מקומיות (ללא פרודקשן)

הקבצים ב־`tests/poster-*-fixture.sql` יוצרים אובייקטי דשבורד **מזויפים** על DB חד־פעמי. אין להריץ אותם על פרויקט אמיתי.
