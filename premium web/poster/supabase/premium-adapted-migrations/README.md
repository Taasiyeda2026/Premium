# Premium-adapted Supabase migrations (DO NOT APPLY WITHOUT APPROVAL)

Verified Premium program identifiers from live Dashboard `public.activities`:
- gefen_number = '52279'  (אופק פרימיום)
- activity_season = 'school_2027'

These files are mechanically adapted from the SpaceTech source migrations:
- schema poster_private → premium_poster_private
- RPC spacetech_poster → premium_poster
- RPC spacetech_school_logo → premium_school_logo
- bucket spacetech-posters → premium-posters
- gefen_number 57651 → 52279

They are NOT applied. Review, adjust grants/RLS against production, then apply only with explicit approval.
Original SpaceTech migrations remain in ../migrations/ for reference.
