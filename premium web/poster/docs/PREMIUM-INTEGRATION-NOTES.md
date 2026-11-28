# Premium integration notes (post-transfer)

## Verified program identifiers
Queried from Dashboard project `szinlhjuwyiyszdpsdop` / `public.activities`:

| gefen_number | activity_season | activity_name | status sample |
|---:|---|---|---|
| **52279** | **school_2027** | אופק פרימיום | פתוח (7+) |
| 960 | regular | יזמות פרימיום | סגור |

Production filter for Premium posters must use `gefen_number = '52279'` and `activity_season = 'school_2027'`. Do not use SpaceTech `57651`.

## Cloud enablement (blocked until approval)
- Browser client defaults to `posterCloudConfig.enabled !== true` → throws `premium_integration_required`.
- Adapted SQL lives in `supabase/premium-adapted-migrations/` (not applied).
- Edge function source adapted under `supabase/functions/premium-poster-media/`.
- Dashboard bridge reference: `external-references/dashboard_system/premium-bridge.html` (must be deployed to dashboard_system; not part of this repo).

## Local preview
`poster.html?preview=1` on localhost opens the editor without cloud auth for visual/PDF QA.
